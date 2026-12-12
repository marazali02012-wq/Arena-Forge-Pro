'use strict';
// The relay's anti-cheat gates remain in force. A hash alone cannot establish a winner.
function checkTerminal(room,winner,reason){
 if(reason==='concede')return winner!==0&&room.concedeFrom===3-winner?null:'invalid_concession';
 const f=room.terminal;
 if(!f||f.matchId!==room.id||f.winnerSeat!==winner||f.resultReason!==reason||
   ![...room.results.values()].every(r=>r.resultId===f.resultId&&r.reason===reason))return 'terminal_mismatch';
 const st=room.lastState;
 if(!st||!room.maxHp||!Number.isFinite(st.elapsed))return 'missing_final_state';
 if(room.modeId==='flag')return reason==='flags'?null:'invalid_flag_end';
 const ratio=(hp,max)=>hp.reduce((sum,x)=>sum+x,0)/max;
 const a=ratio(st.a,room.maxHp.a),b=ratio(st.e,room.maxHp.e);
 if(!Number.isFinite(a+b))return 'invalid_health';
 if(reason==='portal')return (winner===1&&b===0&&a>0)||(winner===2&&a===0&&b>0)?null:'invalid_portal_end';
 if(!['timeout','draw'].includes(reason)||st.elapsed<179)return 'invalid_time_end';
 const expected=Math.abs(a-b)<1e-9?0:a>b?1:2;
 return winner===expected?null:'health_winner_mismatch';
}
function validReceipt(data,win,lose,draw){
 const w=data?.winner,l=data?.loser;
 const valid=e=>Number.isSafeInteger(e?.after)&&e.after>=0&&Number.isSafeInteger(e?.delta);
 return data?.ok===true&&((data.applied===true&&!data.duplicate)||(data.applied===false&&data.duplicate===true))&&
   valid(w)&&valid(l)&&w.user_id===win&&l.user_id===lose&&
   (draw?w.delta===0&&l.delta===0:w.delta>=0&&l.delta<=0);
}
module.exports={checkTerminal,validReceipt};
