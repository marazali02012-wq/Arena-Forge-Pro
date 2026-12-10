from pathlib import Path
p=Path("fixture.js")
s=p.read_text()
s=s.replace("setup(team,lane,s){", "setup(team,lane,s){")
s=s.replace("b=make('af37_kilicli_asker',opp", "b=make('af37_agir_zirhli',opp")
Path('control-fixture.js').write_text(s)
s=Path('verify.py').read_text().replace("'fixture.js'","'control-fixture.js'")
Path('verify-control.py').write_text(s)
