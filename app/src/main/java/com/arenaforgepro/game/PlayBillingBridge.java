package com.arenaforgepro.game;

import android.app.Activity;
import android.net.Uri;
import android.os.Handler;
import android.os.Looper;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;

import com.android.billingclient.api.AccountIdentifiers;
import com.android.billingclient.api.BillingClient;
import com.android.billingclient.api.BillingClientStateListener;
import com.android.billingclient.api.BillingFlowParams;
import com.android.billingclient.api.BillingResult;
import com.android.billingclient.api.PendingPurchasesParams;
import com.android.billingclient.api.ProductDetails;
import com.android.billingclient.api.Purchase;
import com.android.billingclient.api.QueryProductDetailsParams;
import com.android.billingclient.api.QueryPurchasesParams;

import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Pattern;

/**
 * V328 AFPPlayNative: Google Play Billing (PBL 9) köprüsü — yalnızca gelişim mağazası ürünleri.
 * Bu sınıf ÖDÜL VERMEZ, satın alımı TÜKETMEZ/ONAYLAMAZ: satın alma jetonu oyuna olay olarak iletilir,
 * oyun sunucuya doğrulatır; sunucu ödülü veritabanına yazdıktan sonra Google consume çağrısını yapar.
 * Satın alma, sunucunun verdiği hesap özeti (obfuscatedAccountId) ve niyet (obfuscatedProfileId) ile başlatılır.
 * Olaylar: window.AFPGrowthStoreV328.onNativeEvent(json) (yoksa AFPPlayBillingV175) —
 *   products | purchase | pending | cancelled | error | restore_complete | ready
 * Köprü yalnızca yerel oyun sayfası (HOST) yüklüyken çalışır.
 */
final class PlayBillingBridge {
    static final Set<String> PRODUCTS = Collections.unmodifiableSet(new HashSet<>(Arrays.asList(
            "afp_growth_small_v1", "afp_growth_medium_v1", "afp_growth_large_v1",
            "afp_growth_legend_v1", "afp_premium_season_v1")));
    private static final Pattern HEX64 = Pattern.compile("^[0-9a-f]{64}$");
    private static final long[] RETRY_MS = {2_000, 5_000, 15_000, 30_000, 60_000};

    interface PageAccess {
        WebView game();
        boolean isLocalPage(Uri uri);
    }

    private final Activity activity;
    private final PageAccess page;
    private final Handler main = new Handler(Looper.getMainLooper());
    private final Map<String, ProductDetails> details = new HashMap<>();
    private BillingClient billing;
    private volatile boolean connected;
    private volatile boolean destroyed;
    private volatile boolean pageLocal;
    private boolean flowActive;
    private int retry;

    PlayBillingBridge(Activity activity, PageAccess page) {
        this.activity = activity;
        this.page = page;
        billing = BillingClient.newBuilder(activity)
                .setListener(this::onPurchasesUpdated)
                .enablePendingPurchases(PendingPurchasesParams.newBuilder().enableOneTimeProducts().build())
                .enableAutoServiceReconnection()
                .build();
        connect();
    }

    /** WebView sayfası değiştiğinde GameActivity çağırır (UI iş parçacığı). */
    void onPageChanged(String url) {
        pageLocal = url != null && page.isLocalPage(Uri.parse(url));
    }

    void onResume() {
        // Uygulama dışında tamamlanan ödemeler (bekleyen ödeme, Play Store'dan alım) için yeniden tara.
        if (connected && pageLocal) queryPurchases(false);
    }

    void destroy() {
        destroyed = true;
        main.removeCallbacksAndMessages(null);
        if (billing != null) billing.endConnection();
        billing = null;
    }

    private void connect() {
        if (destroyed || billing == null) return;
        billing.startConnection(new BillingClientStateListener() {
            @Override
            public void onBillingSetupFinished(BillingResult result) {
                if (result.getResponseCode() == BillingClient.BillingResponseCode.OK) {
                    connected = true;
                    retry = 0;
                    emit(event("ready"));
                } else {
                    connected = false;
                    emit(error("setup", result));
                    scheduleReconnect();
                }
            }

            @Override
            public void onBillingServiceDisconnected() {
                connected = false;
                scheduleReconnect();
            }
        });
    }

    private void scheduleReconnect() {
        if (destroyed) return;
        long delay = RETRY_MS[Math.min(retry++, RETRY_MS.length - 1)];
        main.postDelayed(this::connect, delay);
    }

    // ---- JavaScript arayüzü (WebView iş parçacığında çağrılır) ----

    @JavascriptInterface
    public boolean isReady() {
        return pageLocal && connected && !destroyed;
    }

    @JavascriptInterface
    public boolean getProducts() {
        if (!isReady()) return false;
        main.post(this::queryProducts);
        return true;
    }

    @JavascriptInterface
    public boolean buy(String productId, String accountId, String intent) {
        if (!BuildConfig.NEW_GROWTH_PURCHASES_ENABLED) return false;
        if (!isReady() || productId == null || !PRODUCTS.contains(productId)) return false;
        if (accountId == null || !HEX64.matcher(accountId).matches()) return false;
        if (intent == null || !HEX64.matcher(intent).matches()) return false;
        main.post(() -> launch(productId, accountId, intent));
        return true;
    }

    @JavascriptInterface
    public boolean restore() {
        if (!isReady()) return false;
        main.post(() -> queryPurchases(true));
        return true;
    }

    // ---- Play işlemleri (ana iş parçacığı) ----

    private void queryProducts() {
        if (billing == null) return;
        List<QueryProductDetailsParams.Product> list = new ArrayList<>();
        for (String id : PRODUCTS) {
            list.add(QueryProductDetailsParams.Product.newBuilder()
                    .setProductId(id).setProductType(BillingClient.ProductType.INAPP).build());
        }
        billing.queryProductDetailsAsync(QueryProductDetailsParams.newBuilder().setProductList(list).build(),
                (result, query) -> {
                    if (result.getResponseCode() != BillingClient.BillingResponseCode.OK) {
                        emit(error("products", result));
                        return;
                    }
                    JSONArray out = new JSONArray();
                    synchronized (details) {
                        for (ProductDetails d : query.getProductDetailsList()) {
                            if (!PRODUCTS.contains(d.getProductId())) continue;
                            ProductDetails.OneTimePurchaseOfferDetails offer = firstOffer(d);
                            if (offer == null) continue;
                            details.put(d.getProductId(), d);
                            JSONObject o = new JSONObject();
                            try {
                                o.put("productId", d.getProductId());
                                o.put("price", offer.getFormattedPrice());
                                o.put("priceMicros", offer.getPriceAmountMicros());
                                o.put("currency", offer.getPriceCurrencyCode());
                            } catch (JSONException ignored) { }
                            out.put(o);
                        }
                    }
                    JSONObject e = event("products");
                    try { e.put("products", out); } catch (JSONException ignored) { }
                    emit(e);
                });
    }

    private static ProductDetails.OneTimePurchaseOfferDetails firstOffer(ProductDetails d) {
        List<ProductDetails.OneTimePurchaseOfferDetails> offers = d.getOneTimePurchaseOfferDetailsList();
        return offers == null || offers.isEmpty() ? null : offers.get(0);
    }

    private void launch(String productId, String accountId, String intent) {
        if (!BuildConfig.NEW_GROWTH_PURCHASES_ENABLED) { emit(errorCode("sales_disabled", -1)); return; }
        if (billing == null || flowActive) {
            emit(errorCode("busy", -1));
            return;
        }
        ProductDetails d;
        synchronized (details) { d = details.get(productId); }
        if (d == null) {
            emit(errorCode("product_unavailable", -1));
            return;
        }
        BillingFlowParams.ProductDetailsParams.Builder pd = BillingFlowParams.ProductDetailsParams.newBuilder().setProductDetails(d);
        ProductDetails.OneTimePurchaseOfferDetails offer = firstOffer(d);
        if (offer != null && offer.getOfferToken() != null) pd.setOfferToken(offer.getOfferToken());
        BillingFlowParams params = BillingFlowParams.newBuilder()
                .setProductDetailsParamsList(Collections.singletonList(pd.build()))
                .setObfuscatedAccountId(accountId)
                .setObfuscatedProfileId(intent)
                .build();
        BillingResult r = billing.launchBillingFlow(activity, params);
        if (r.getResponseCode() == BillingClient.BillingResponseCode.OK) flowActive = true;
        else if (r.getResponseCode() == BillingClient.BillingResponseCode.ITEM_ALREADY_OWNED) queryPurchases(false); // tüketilmemiş önceki alım: sunucuya yeniden gönder
        else emit(error("launch", r));
    }

    private void onPurchasesUpdated(BillingResult result, List<Purchase> purchases) {
        flowActive = false;
        int code = result.getResponseCode();
        if (code == BillingClient.BillingResponseCode.OK && purchases != null) {
            for (Purchase p : purchases) emitPurchase(p);
        } else if (code == BillingClient.BillingResponseCode.USER_CANCELED) {
            emit(event("cancelled"));
        } else if (code == BillingClient.BillingResponseCode.ITEM_ALREADY_OWNED) {
            queryPurchases(false);
        } else {
            emit(error("purchase", result));
        }
    }

    private void queryPurchases(boolean announceDone) {
        if (billing == null) return;
        billing.queryPurchasesAsync(QueryPurchasesParams.newBuilder().setProductType(BillingClient.ProductType.INAPP).build(),
                (result, list) -> {
                    if (result.getResponseCode() != BillingClient.BillingResponseCode.OK) {
                        emit(error("restore", result));
                        return;
                    }
                    int n = 0;
                    if (list != null) for (Purchase p : list) n += emitPurchase(p) ? 1 : 0;
                    if (announceDone) {
                        JSONObject e = event("restore_complete");
                        try { e.put("count", n); } catch (JSONException ignored) { }
                        emit(e);
                    }
                });
    }

    private boolean emitPurchase(Purchase p) {
        String productId = null;
        for (String id : p.getProducts()) if (PRODUCTS.contains(id)) productId = id;
        if (productId == null) return false;
        JSONObject e;
        if (p.getPurchaseState() == Purchase.PurchaseState.PURCHASED) {
            e = event("purchase");
        } else if (p.getPurchaseState() == Purchase.PurchaseState.PENDING) {
            e = event("pending");     // ödeme tamamlanınca onPurchasesUpdated / onResume yeniden bildirir
        } else {
            return false;
        }
        try {
            e.put("productId", productId);
            if (p.getPurchaseState() == Purchase.PurchaseState.PURCHASED) e.put("purchaseToken", p.getPurchaseToken());
            AccountIdentifiers ids = p.getAccountIdentifiers();
            if (ids != null && ids.getObfuscatedProfileId() != null) e.put("intent", ids.getObfuscatedProfileId());
        } catch (JSONException ignored) { }
        emit(e);
        return true;
    }

    // ---- Olay gönderimi ----

    private static JSONObject event(String type) {
        JSONObject o = new JSONObject();
        try { o.put("type", type); } catch (JSONException ignored) { }
        return o;
    }

    private static JSONObject error(String stage, BillingResult r) {
        return errorCode(stage, r.getResponseCode());
    }

    private static JSONObject errorCode(String stage, int code) {
        JSONObject o = event("error");
        try {
            o.put("stage", stage);
            o.put("code", code);
            o.put("retryable", code == BillingClient.BillingResponseCode.SERVICE_UNAVAILABLE
                    || code == BillingClient.BillingResponseCode.SERVICE_DISCONNECTED
                    || code == BillingClient.BillingResponseCode.NETWORK_ERROR
                    || code == BillingClient.BillingResponseCode.ERROR);
        } catch (JSONException ignored) { }
        return o;
    }

    private void emit(JSONObject e) {
        final String json = e.toString();
        main.post(() -> {
            WebView w = page.game();
            if (destroyed || w == null || !pageLocal) return;
            w.evaluateJavascript("(function(e){var t=window.AFPGrowthStoreV328||window.AFPPlayBillingV175;"
                    + "if(t&&typeof t.onNativeEvent==='function')t.onNativeEvent(e);})(" + JSONObject.quote(json) + ")", null);
        });
    }
}
