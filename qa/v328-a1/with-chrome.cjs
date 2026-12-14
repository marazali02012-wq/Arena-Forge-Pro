'use strict';
// Runs a Playwright script with the headless Chromium unpacked from npm @sparticuz/chromium (user-approved 14.12.2026).
// Usage: AFP_CHROME=/tmp/chromium node with-chrome.cjs SCRIPT.cjs ARGS...
const pw=require('playwright');
const exe=process.env.AFP_CHROME||'/tmp/chromium';
const extra=['--no-sandbox','--no-zygote','--use-gl=angle','--use-angle=swiftshader'];
const orig=pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch=(o={})=>orig({...o,executablePath:exe,args:[...(o.args||[]),...extra]});
const script=require('path').resolve(process.argv[2]);
process.argv.splice(1,2,script);
require(script);
