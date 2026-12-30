#!/bin/bash
# do.sh: đo chuyển động của Dien và Tran3 (chỗ giật, trượt chân, đứng im)
T=$(mktemp -d); node_modules/.bin/esbuild do2.ts --bundle --platform=node --format=cjs --outfile=$T/do.cjs --log-level=error --jsx=automatic && node -e 'globalThis.window=globalThis;window.addEventListener=()=>{};window.location={href:"",search:"",origin:""};globalThis.document={createElement:()=>({getContext:()=>new Proxy({},{get:()=>()=>({addColorStop(){}})}),style:{}}),head:{appendChild(){}},addEventListener(){},documentElement:{style:{}}};require(process.argv[1])' $T/do.cjs
