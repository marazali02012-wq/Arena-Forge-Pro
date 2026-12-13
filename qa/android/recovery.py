"""Android source contract only. Device crash and memory tests remain separate."""
from pathlib import Path
s=next(Path('app/src/main/java').rglob('GameActivity.java')).read_text()
assert 'boolean onRenderProcessGone(' in s
block=s.split('boolean onRenderProcessGone(')[1].split('@Override')[0]
for step in ['loadingGeneration++','removeView(view)','view.destroy()','game = null','showLoadError()','return true']:
    block=block.split(step,1)[1]
assert 'if (game == null)' in s.split('loading.setOnClickListener(v ->')[1].split('game.loadUrl')[0]
assert 'recreate();' in s
assert 'generation == loadingGeneration && !pageReady && !loadingFailed' in s
