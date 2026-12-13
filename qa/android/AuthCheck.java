package com.arenaforgepro.game;
public class AuthCheck {
    public static void main(String[] args) {
        String base = "https://example.test/auth/v1/authorize";
        String back = "com.test://auth-callback";
        String query = "?provider=google&redirect_to=com.test%3A%2F%2Fauth-callback%3Fafp_google%3D1%26afp_tx%3D"
            + "x".repeat(27) + "&code_challenge=" + "a".repeat(43) + "&code_challenge_method=s256";
        if (!GoogleRequest.accepts(base+query, base, back)) throw new AssertionError();
        for (String bad : new String[]{base+":443"+query, base+query+"&provider=other",
                base+query.replace("s256","plain"),base+query.replace("com.test","other"),
                base+query.replace("https","http")+"#fragment",base+query.replace("afp_tx","other"),
                base.replace("example","user@example")+query,base+query+"&redirect_to=elsewhere"}) {
            if (GoogleRequest.accepts(bad,base,back)) throw new AssertionError(bad);
        }
    }
}
