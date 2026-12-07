from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
mark='        game = new WebView(this);'
assert s.count(mark)==1 and 'setWebContentsDebuggingEnabled' not in s
p.write_text(s.replace(mark,'        if (BuildConfig.DEBUG) WebView.setWebContentsDebuggingEnabled(true); // generated CI-only copy\n'+mark,1))
