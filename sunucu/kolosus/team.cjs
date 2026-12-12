'use strict';
function teamCommand(team,cmd){
 if(team==='A')return {...cmd,side:'ally'};
 if(team==='B')return {...cmd,side:'enemy',x:1-(cmd.x??.35)};
 throw Error('unknown team');
}
if(typeof module!=='undefined')module.exports={teamCommand};
