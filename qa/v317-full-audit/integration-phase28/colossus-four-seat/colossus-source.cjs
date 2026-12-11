'use strict';
const {readFileSync}=require('node:fs');
const {createHash}=require('node:crypto');

// Only review artifacts with a known source hash can enter this isolated pilot.
const approved=[
 '6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c',
 '80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d',
 '297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667',
 // Combat/resource source outside online-foundation is byte-identical to 297901b0.
 'a895baa2b0719caa742e584036c6670c51b11e06388f2e4f28f901652abb0e12'
];

function readApprovedSource(path,{clientContract=false}={}){
 const raw=readFileSync(path);
 const hash=createHash('sha256').update(raw).digest('hex');
 const contractOnly=[
   'af196cb3808279c67ee2fc7ecacfeb3ed66e47580180dd2af197fa2dcd234832',
 ];
 if(!approved.includes(hash)&&!(clientContract&&contractOnly.includes(hash)))throw new Error('unsupported_colossus_source');
 return {text:raw.toString('utf8'),hash};
}
module.exports={readApprovedSource};
