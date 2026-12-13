package com.arenaforgepro.game;

import java.util.regex.Pattern;

/** Match the canonical URLSearchParams output of AFPGoogleOAuth.start. */
final class GoogleRequest {
    private GoogleRequest() {}

    static boolean accepts(String url, String endpoint, String callback) {
        String redirect = callback.replace("://", "%3A%2F%2F") + "%3Fafp_google%3D1%26afp_tx%3D";
        String prefix = endpoint + "?provider=google&redirect_to=" + redirect;
        // The transaction is 20 random bytes and the S256 challenge is 32 bytes.
        return url != null && url.length() < 1024 && url.matches(Pattern.quote(prefix)
                + "[A-Za-z0-9_-]{27}&code_challenge=[A-Za-z0-9_-]{43}&code_challenge_method=s256");
    }
}
