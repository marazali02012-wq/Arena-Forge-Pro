import java.util.*;import java.util.regex.*;
class GateSmoke {
 static class BuildConfig { static final boolean NEW_GROWTH_PURCHASES_ENABLED=false; }
 static final Set<String> PRODUCTS=Set.of("test_sku"); static final Pattern HEX64=Pattern.compile("[0-9a-f]{64}");
 static class Main {int count; void post(Runnable r){count++;r.run();}}
 Main main=new Main();int launches,restores,rejected;
 boolean isReady(){return true;}
 void queryPurchases(boolean restore){if(restore)restores++;}
 String errorCode(String code,int value){return code;} void emit(String s){rejected++;}
 public boolean buy(String productId, String accountId, String intent) {
        if (!BuildConfig.NEW_GROWTH_PURCHASES_ENABLED) return false;
        if (!isReady() || productId == null || !PRODUCTS.contains(productId)) return false;
        if (accountId == null || !HEX64.matcher(accountId).matches()) return false;
        if (intent == null || !HEX64.matcher(intent).matches()) return false;
        main.post(() -> launch(productId, accountId, intent));
        return true;
    }
public boolean restore() {
        if (!isReady()) return false;
        main.post(() -> queryPurchases(true));
        return true;
    }
private void launch(String productId,String accountId,String intent){
        if (!BuildConfig.NEW_GROWTH_PURCHASES_ENABLED) { emit(errorCode("sales_disabled", -1)); return; }
 launches++;
 }
 public static void main(String[] a){
 GateSmoke g=new GateSmoke();String id="a".repeat(64);
 if(g.buy("test_sku",id,id)||g.main.count!=0||g.launches!=0)throw new AssertionError("purchase gate");
 g.launch("test_sku",id,id); if(g.launches!=0||g.rejected!=1)throw new AssertionError("launch gate");
 if(!g.restore()||g.main.count!=1||g.restores!=1)throw new AssertionError("restore preserved");
 System.out.println("PASS native sales-off gate, no new purchase post or launch; restore path remains callable in mock.");
 }
}
