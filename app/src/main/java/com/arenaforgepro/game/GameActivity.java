package com.arenaforgepro.game;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.ColorDrawable;
import android.os.Handler;
import android.os.Looper;
import android.util.TypedValue;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.JsResult;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.window.OnBackInvokedDispatcher;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import org.json.JSONObject;

public final class GameActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private static final String START = "https://" + HOST + "/assets/www/index.html";
    private WebView game;
    private FrameLayout loading;
    private TextView loadingLabel;
    private ProgressBar loadingProgress;
    private boolean loadingFailed;
    private long loadingGeneration;
    private boolean waitingForBack;
    private AlertDialog exitDialog;
    private AlertDialog gameDialog;
    private PlayUpdateGate updateGate;
    private PlayBillingBridge billingBridge;

    @Override
    @SuppressLint("SetJavaScriptEnabled")
    public void onCreate(Bundle state) {
        super.onCreate(state);
        // Draw the game into the landscape display-cutout region instead of leaving a black stripe.
        // HTML viewport-fit=cover and safe-area CSS handle control spacing independently.
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams windowParams = getWindow().getAttributes();
            windowParams.layoutInDisplayCutoutMode = Build.VERSION.SDK_INT >= 30
                    ? WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_ALWAYS
                    : WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(windowParams);
        }
        // KÖK NEDEN (sol şerit): Android 14 ve öncesinde DecorView varsayılan olarak "fitsSystemWindows"
        // davranır ve içerik alanını uyumluluk ekleri (systemBars | displayCutout) kadar içeri çeker.
        // İmmersive modda sistem çubukları gizli olduğu için onların payı 0 olur, ama yataydaki ön kamera
        // deliğinin (DisplayCutout) payı gizlenemez: içerik soldan ~110 px içeri itilir ve pencere arka
        // planı (#111827) şerit olarak görünür. layoutInDisplayCutoutMode tek başına bunu çözmez; pencere
        // çentiğe uzansa da DecorView içerik alanını yine kırpar. Bu yüzden DecorView'ın ekleri
        // uygulaması kapatılır; WebView tam ekranı kaplar, düğmeler CSS env(safe-area-inset-*) ile korunur.
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
        }
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.rgb(17, 24, 39));

        game = new WebView(this);
        game.setBackgroundColor(Color.rgb(17, 24, 39));
        game.setOverScrollMode(View.OVER_SCROLL_NEVER);
        game.setWebViewClient(new LocalGameClient());
        game.setWebChromeClient(new GameChromeClient());
        WebSettings settings = game.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setSupportMultipleWindows(false);
        settings.setSupportZoom(false);
        settings.setBuiltInZoomControls(false);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        root.addView(game, new FrameLayout.LayoutParams(-1, -1));

        addLoadingScreen(root);

        // Kök görünüme çentik/sistem çubuğu payı uygulanmaz (sola şerit bırakır). DecorView artık klavye
        // için de yer açmadığından, giriş ekranındaki adjustResize davranışı korunur: yalnız klavye
        // yüksekliği kadar alt boşluk verilir. Sol, sağ ve üst boşluk her zaman 0'dır.
        if (Build.VERSION.SDK_INT >= 30) {
            root.setOnApplyWindowInsetsListener((view, insets) -> {
                int imeBottom = insets.getInsets(WindowInsets.Type.ime()).bottom;
                view.setPadding(0, 0, 0, imeBottom);
                return insets;
            });
        }
        if (!BuildConfig.DEBUG) updateGate = new PlayUpdateGate(this, root, game, () -> {
            if (exitDialog != null) exitDialog.dismiss();
            if (gameDialog != null) gameDialog.cancel();
        });
        setContentView(root);
        immersive();
        root.requestApplyInsets();
        if (Build.VERSION.SDK_INT >= 33) {
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
                    OnBackInvokedDispatcher.PRIORITY_DEFAULT, this::handleBack);
        }
        // v3.60.306: "Google ile devam et" için güvenli köprü (yalnız yerel oyun sayfası; yalnız Supabase Google giriş adresi açılır).
        game.addJavascriptInterface(new AuthBridge(), "AFPAndroidAuth");
        // V328: Google Play Billing köprüsü. Ödül vermez, tüketmez; jetonu sunucu doğrulaması için oyuna iletir.
        billingBridge = new PlayBillingBridge(this, new PlayBillingBridge.PageAccess() {
            @Override public WebView game() { return game; }
            @Override public boolean isLocalPage(Uri uri) { return isLocal(uri); }
        });
        game.addJavascriptInterface(billingBridge, "AFPPlayNative");
        captureAuthCallback(getIntent());
        game.loadUrl(START);
        if (BuildConfig.DIAG) startLayoutDiagnostics(root);
    }

    private int splashDp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private void addLoadingScreen(FrameLayout root) {
        loading = new FrameLayout(this);
        loading.setBackgroundColor(0xff101621);
        ImageView artwork = new ImageView(this);
        artwork.setScaleType(ImageView.ScaleType.CENTER_CROP);
        try (InputStream stream = getAssets().open("launch/war-arena.webp")) {
            artwork.setImageDrawable(Drawable.createFromStream(stream, null));
        } catch (IOException ignored) {
            // Keep the loading controls available if the artwork cannot be read.
        }
        loading.addView(artwork, new FrameLayout.LayoutParams(-1, -1));

        View shade = new View(this);
        shade.setBackground(new GradientDrawable(GradientDrawable.Orientation.BOTTOM_TOP,
                new int[]{0xff090c17, 0xc0090c17, Color.TRANSPARENT}));
        loading.addView(shade, new FrameLayout.LayoutParams(-1, splashDp(136), Gravity.BOTTOM));

        LinearLayout controls = new LinearLayout(this);
        controls.setOrientation(LinearLayout.VERTICAL);
        controls.setGravity(Gravity.CENTER);
        controls.setPadding(splashDp(24), splashDp(10), splashDp(24), splashDp(20));
        TextView title = new TextView(this);
        title.setText("ARENA FORGE PRO");
        title.setTextColor(0xffffe3a5);
        title.setTextSize(23);
        title.setTypeface(null, android.graphics.Typeface.BOLD);
        title.setLetterSpacing(0.11f);
        title.setGravity(Gravity.CENTER);
        controls.addView(title, new LinearLayout.LayoutParams(-1, -2));

        loadingLabel = new TextView(this);
        loadingLabel.setText("Oyun dosyaları yükleniyor…");
        loadingLabel.setTextColor(0xfffff1d8);
        loadingLabel.setTextSize(14);
        loadingLabel.setGravity(Gravity.CENTER);
        controls.addView(loadingLabel, new LinearLayout.LayoutParams(-1, -2));

        loadingProgress = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        loadingProgress.setMax(100);
        loadingProgress.setContentDescription("Oyun yükleme durumu");
        loadingProgress.setProgressTintList(android.content.res.ColorStateList.valueOf(0xfff2be64));
        LinearLayout.LayoutParams bar = new LinearLayout.LayoutParams(-1, splashDp(8));
        bar.topMargin = splashDp(6);
        controls.addView(loadingProgress, bar);
        loading.addView(controls, new FrameLayout.LayoutParams(
                Math.min(splashDp(400), getResources().getDisplayMetrics().widthPixels), -2,
                Gravity.BOTTOM | Gravity.CENTER_HORIZONTAL));
        root.addView(loading, new FrameLayout.LayoutParams(-1, -1));
    }

    private void waitForGamePaint(long generation, int attemptsLeft) {
        if (isDestroyed() || loadingFailed || generation != loadingGeneration) return;
        game.evaluateJavascript("Boolean(window.afp309BootReady)", ready -> {
            if (isDestroyed() || loadingFailed || generation != loadingGeneration) return;
            if ("true".equals(ready)) {
                game.postVisualStateCallback(generation, new WebView.VisualStateCallback() {
                    @Override
                    public void onComplete(long requestId) {
                        if (isDestroyed() || loadingFailed || requestId != loadingGeneration) return;
                        loadingProgress.setProgress(100);
                        loading.setVisibility(View.GONE);
                        pageReady = true;
                        if (pendingAuthCallback != null) deliverAuthCallback(0);
                    }
                });
            } else if (attemptsLeft > 0) {
                loading.postDelayed(() -> waitForGamePaint(generation, attemptsLeft - 1), 100);
            } else {
                showLoadError();
            }
        });
    }

    private void showLoadError() {
        loadingFailed = true;
        loadingLabel.setText("Oyun açılamadı. Tekrar denemek için dokun.");
        loadingProgress.setVisibility(View.GONE);
        loading.setVisibility(View.VISIBLE);
        loading.setOnClickListener(v -> {
            loading.setOnClickListener(null);
            if (game == null) {
                recreate();
                return;
            }
            loadingGeneration++;
            loadingFailed = false;
            loadingLabel.setText("Oyun dosyaları yükleniyor…");
            loadingProgress.setProgress(0);
            loadingProgress.setVisibility(View.VISIBLE);
            game.loadUrl(START);
        });
    }

    // ---- Yalnız test APK (BuildConfig.DIAG): sol şeridin hangi katmanda oluştuğunu cihazda ölçer. ----
    // İlk 25 sn: pencere arka planı KIRMIZI, kök görünüm YEŞİL, WebView arka planı MAVİ. Şeridin rengi kaynağı gösterir.
    // Release AAB'de DIAG=false olduğundan bu kod hiç çalışmaz.
    private TextView diag;
    private final Handler diagHandler = new Handler(Looper.getMainLooper());
    private String diagJs = "";

    private void startLayoutDiagnostics(FrameLayout root) {
        getWindow().setBackgroundDrawable(new ColorDrawable(Color.RED));
        root.setBackgroundColor(Color.GREEN);
        game.setBackgroundColor(Color.BLUE);
        diag = new TextView(this);
        diag.setTextColor(Color.WHITE);
        diag.setBackgroundColor(Color.argb(200, 0, 0, 0));
        diag.setTextSize(TypedValue.COMPLEX_UNIT_SP, 10);
        diag.setPadding(12, 6, 12, 6);
        root.addView(diag, new FrameLayout.LayoutParams(-2, -2, Gravity.TOP | Gravity.CENTER_HORIZONTAL));
        final long t0 = System.currentTimeMillis();
        diagHandler.post(new Runnable() {
            @Override public void run() {
                if (game == null || isFinishing()) return;
                long sec = (System.currentTimeMillis() - t0) / 1000;
                if (sec >= 25) {
                    getWindow().setBackgroundDrawable(new ColorDrawable(Color.rgb(17, 24, 39)));
                    root.setBackgroundColor(Color.rgb(17, 24, 39));
                    game.setBackgroundColor(Color.rgb(17, 24, 39));
                    root.removeView(diag);
                    return;
                }
                game.evaluateJavascript("(function(){var d=document.createElement('div');d.style.cssText='position:fixed;left:env(safe-area-inset-left,0px);right:env(safe-area-inset-right,0px);top:0;height:1px;pointer-events:none';document.documentElement.appendChild(d);var r=d.getBoundingClientRect();d.remove();return 'iw='+innerWidth+'x'+innerHeight+' dpr='+devicePixelRatio+' scr='+screen.width+'x'+screen.height+' safeL='+r.left+' safeR='+(innerWidth-r.right)+' vvL='+(window.visualViewport?visualViewport.offsetLeft:'-');})()",
                        v -> diagJs = v == null ? "" : v.replace("\"", ""));
                diag.setText(describeLayout(root) + "\nJS " + diagJs + "  [" + (25 - sec) + " sn]");
                diagHandler.postDelayed(this, 1000);
            }
        });
    }

    private static String box(View v) {
        int[] p = new int[2];
        v.getLocationOnScreen(p);
        return "x" + p[0] + " y" + p[1] + " w" + v.getWidth() + " h" + v.getHeight()
                + (v.getPaddingLeft() + v.getPaddingRight() + v.getPaddingTop() + v.getPaddingBottom() > 0
                ? " pad" + v.getPaddingLeft() + "," + v.getPaddingTop() + "," + v.getPaddingRight() + "," + v.getPaddingBottom() : "");
    }

    private String describeLayout(View root) {
        StringBuilder b = new StringBuilder();
        b.append("SDK ").append(Build.VERSION.SDK_INT).append(" ").append(Build.MANUFACTURER).append(" ").append(Build.MODEL);
        if (Build.VERSION.SDK_INT >= 30) {
            android.graphics.Rect m = getWindowManager().getCurrentWindowMetrics().getBounds();
            android.graphics.Rect mx = getWindowManager().getMaximumWindowMetrics().getBounds();
            b.append(" rot").append(getDisplay().getRotation()).append(" win ").append(m.toShortString()).append(" max ").append(mx.toShortString());
        }
        View decor = getWindow().getDecorView();
        View content = findViewById(android.R.id.content);
        b.append("\nDECOR ").append(box(decor)).append(" | CONTENT ").append(box(content));
        b.append("\nROOT ").append(box(root)).append(" | WEBVIEW ").append(box(game));
        WindowInsets in = decor.getRootWindowInsets();
        if (in != null) {
            if (Build.VERSION.SDK_INT >= 28 && in.getDisplayCutout() != null) {
                android.view.DisplayCutout c = in.getDisplayCutout();
                b.append("\nCUTOUT L").append(c.getSafeInsetLeft()).append(" T").append(c.getSafeInsetTop())
                        .append(" R").append(c.getSafeInsetRight()).append(" B").append(c.getSafeInsetBottom());
            } else b.append("\nCUTOUT yok");
            if (Build.VERSION.SDK_INT >= 30) {
                b.append(" | BARS ").append(in.getInsets(WindowInsets.Type.systemBars()))
                        .append(" | BARS(gizli dahil) ").append(in.getInsetsIgnoringVisibility(WindowInsets.Type.systemBars()));
            }
        }
        return b.toString();
    }

    // ---- v3.60.306 Google ile devam et ----
    // Google, uygulama içi WebView'da OAuth girişini engeller. Giriş sayfası Chrome Custom Tab'da açılır,
    // Supabase PKCE kodunu <paket adı>://auth-callback adresine yollar, kod buradan oyuna verilir.
    private static final String AUTH_HOST = "lvjivtnnclaotayncavj.supabase.co";
    private static final String AUTH_PATH = "/auth/v1/authorize";
    private String pendingAuthCallback;
    private boolean pageReady;

    private String authRedirectUri() {
        return getPackageName() + "://auth-callback";
    }

    private final class AuthBridge {
        @JavascriptInterface
        public String redirectUri() {
            return authRedirectUri();
        }

        @JavascriptInterface
        public boolean openExternal(String url) {
            if (!GoogleRequest.accepts(url, "https://" + AUTH_HOST + AUTH_PATH, authRedirectUri())) return false;
            final Uri uri = Uri.parse(url);
            runOnUiThread(() -> openSecureBrowser(uri));
            return true;
        }
    }

    private void openSecureBrowser(Uri uri) {
        Intent intent = new Intent(Intent.ACTION_VIEW, uri);
        intent.addCategory(Intent.CATEGORY_BROWSABLE);
        // Chrome Custom Tab (ek kütüphane gerekmez): oturum anahtarı boş Custom Tabs isteği.
        Bundle extras = new Bundle();
        extras.putBinder("android.support.customtabs.extra.SESSION", null);
        intent.putExtras(extras);
        intent.putExtra("android.support.customtabs.extra.TOOLBAR_COLOR", Color.rgb(17, 24, 39));
        try {
            startActivity(intent);
        } catch (ActivityNotFoundException e) {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, uri));
            } catch (ActivityNotFoundException ignored) {
                deliverAuthError("Google giriş sayfası açılamadı: cihazda tarayıcı yok.");
            }
        }
    }

    private void captureAuthCallback(Intent intent) {
        Uri data = intent == null ? null : intent.getData();
        if (data == null || !data.toString().startsWith(authRedirectUri() + "?")
                || data.getFragment() != null || data.getQueryParameters("afp_tx").size() != 1
                || data.getQueryParameters("afp_google").size() != 1
                || !"1".equals(data.getQueryParameter("afp_google"))
                || !data.getQueryParameter("afp_tx").matches("[A-Za-z0-9_-]{27}")
                || data.getQueryParameters("code").size() > 1) return;
        pendingAuthCallback = data.toString();
        intent.setData(null);
        if (pageReady) deliverAuthCallback(0);
    }

    private void deliverAuthCallback(int attempt) {
        if (game == null || pendingAuthCallback == null) return;
        final String link = pendingAuthCallback;
        game.evaluateJavascript("(function(u){var g=window.AFPGoogleOAuth;if(g&&g.completeFromApp){g.completeFromApp(u);return 'ok';}return 'wait';})("
                + JSONObject.quote(link) + ")", result -> {
            if ("\"ok\"".equals(result)) {
                if (link.equals(pendingAuthCallback)) pendingAuthCallback = null;
            } else if (attempt < 40 && game != null) {
                game.postDelayed(() -> deliverAuthCallback(attempt + 1), 250);
            }
        });
    }

    private void deliverAuthError(String message) {
        if (game == null) return;
        game.evaluateJavascript("(function(m){var e=window.AFQEntry;if(e&&e.googleError)e.googleError(m);})(" + JSONObject.quote(message) + ")", null);
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        captureAuthCallback(intent);
    }

    @Override
    public void onWindowFocusChanged(boolean focused) {
        super.onWindowFocusChanged(focused);
        if (focused) immersive();
    }

    @SuppressWarnings("deprecation")
    private void immersive() {
        if (Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController controller = getWindow().getInsetsController();
            if (controller != null) {
                controller.hide(WindowInsets.Type.systemBars());
                controller.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        } else {
            // LAYOUT_* bayrakları API 28-29'da DecorView'ın çentik/sistem çubuğu payını uygulamasını engeller.
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN);
        }
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        handleBack();
    }

    private void handleBack() {
        if (updateGate != null && updateGate.blocksGame()) return;
        if (game == null || waitingForBack || (exitDialog != null && exitDialog.isShowing())) return;
        waitingForBack = true;
        game.evaluateJavascript("window.AFPAndroidNavigation?.back() === true", handled -> {
            waitingForBack = false;
            if (updateGate != null && updateGate.blocksGame()) return;
            if ("true".equals(handled) || isFinishing() || isDestroyed()) return;
            exitDialog = new AlertDialog.Builder(this)
                    .setMessage("Oyundan çıkılsın mı?")
                    .setNegativeButton("Oyunda kal", null)
                    .setPositiveButton("Çık", (dialog, which) -> finish())
                    .show();
        });
    }

    @Override
    protected void onPause() {
        if (updateGate != null) updateGate.onPause();
        if (game != null) game.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (game != null) game.onResume();
        if (updateGate != null) updateGate.onResume();
        if (billingBridge != null) billingBridge.onResume();
    }

    @Override
    @SuppressWarnings("deprecation")
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (updateGate != null) updateGate.onActivityResult(requestCode, resultCode);
    }

    @Override
    protected void onDestroy() {
        if (updateGate != null) updateGate.destroy();
        if (billingBridge != null) { billingBridge.destroy(); billingBridge = null; }
        if (game != null) {
            ((FrameLayout) game.getParent()).removeView(game);
            game.destroy();
            game = null;
        }
        super.onDestroy();
    }

    private static boolean isLocal(Uri uri) {
        return "https".equals(uri.getScheme()) && HOST.equals(uri.getHost())
                && (uri.getPort() == -1 || uri.getPort() == 443);
    }

    /**
     * WebView, bir WebChromeClient olmadan JavaScript confirm()/alert() çağrılarını sessizce iptal eder.
     * Oyun buluta yedekleme/geri yükleme, hesaba bağlama, loncadan ayrılma ve misafir ilerlemesini
     * kopyalama için confirm() kullanıyor; bu pencereler artık gerçekten gösterilir.
     */
    private final class GameChromeClient extends WebChromeClient {
        private boolean usable() {
            return !isFinishing() && !isDestroyed()
                    && (updateGate == null || !updateGate.blocksGame());
        }

        @Override
        public void onProgressChanged(WebView view, int progress) {
            if (loadingProgress == null || loadingFailed || loading.getVisibility() != View.VISIBLE) return;
            loadingProgress.setProgress(Math.min(99, progress));
            if (progress >= 100) loadingLabel.setText("Ana üs hazırlanıyor…");
        }

        @Override
        public boolean onJsAlert(WebView view, String url, String message, JsResult result) {
            if (!usable()) {
                result.cancel();
                return true;
            }
            gameDialog = new AlertDialog.Builder(GameActivity.this)
                    .setMessage(message)
                    .setCancelable(true)
                    .setPositiveButton("Tamam", (dialog, which) -> result.confirm())
                    .setOnCancelListener(dialog -> result.cancel())
                    .show();
            return true;
        }

        @Override
        public boolean onJsConfirm(WebView view, String url, String message, JsResult result) {
            if (!usable()) {
                result.cancel();
                return true;
            }
            gameDialog = new AlertDialog.Builder(GameActivity.this)
                    .setMessage(message)
                    .setCancelable(true)
                    .setPositiveButton("Tamam", (dialog, which) -> result.confirm())
                    .setNegativeButton("İptal", (dialog, which) -> result.cancel())
                    .setOnCancelListener(dialog -> result.cancel())
                    .show();
            return true;
        }
    }

    private final class LocalGameClient extends WebViewClient {
        @Override
        public boolean onRenderProcessGone(WebView view, android.webkit.RenderProcessGoneDetail detail) {
            if (view != game) return true;
            loadingGeneration++;
            pageReady = false;
            waitingForBack = false;
            if (view.getParent() instanceof FrameLayout) {
                ((FrameLayout) view.getParent()).removeView(view);
            }
            view.destroy();
            game = null;
            if (!isFinishing() && !isDestroyed()) showLoadError();
            return true;
        }

        @Override
        public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
            Uri uri = request.getUrl();
            if (!isLocal(uri)) return null;
            try {
                if ("GET".equals(request.getMethod()) && "/assets/www/index.html".equals(uri.getPath())) {
                    return new WebResourceResponse("text/html", "UTF-8", getAssets().open("www/index.html"));
                }
            } catch (IOException ignored) {
                // Report the failed local load through onReceivedHttpError.
            }
            return new WebResourceResponse("text/plain", "UTF-8", 404, "Not Found", Collections.emptyMap(),
                    new ByteArrayInputStream("Dosya bulunamadı.".getBytes(StandardCharsets.UTF_8)));
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
            Uri url = request.getUrl();
            if (isLocal(url)) return !"/assets/www/index.html".equals(url.getPath());
            if (request.isForMainFrame() && request.hasGesture() && "https".equals(url.getScheme())) {
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, url));
                } catch (ActivityNotFoundException ignored) {
                    // The game remains visible if there is no browser available.
                }
            }
            return true;
        }

        @Override
        public void onPageStarted(WebView view, String url, android.graphics.Bitmap favicon) {
            if (view == game && billingBridge != null) billingBridge.onPageChanged(url);
            if (START.equals(url)) {
                pageReady = false;
                final long generation = ++loadingGeneration;
                // A stalled renderer may never deliver onPageFinished or a paint callback.
                loading.postDelayed(() -> {
                    if (!isDestroyed() && generation == loadingGeneration && !pageReady && !loadingFailed) {
                        showLoadError();
                    }
                }, 60000);
            }
        }

        @Override
        public void onPageFinished(WebView view, String url) {
            if (START.equals(url) && !loadingFailed) waitForGamePaint(loadingGeneration, 100);
        }

        @Override
        public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
            if (request.isForMainFrame()) showLoadError();
        }

        @Override
        public void onReceivedHttpError(WebView view, WebResourceRequest request, WebResourceResponse response) {
            if (request.isForMainFrame()) showLoadError();
        }

    }
}
