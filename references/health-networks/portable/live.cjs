// SPDX-License-Identifier: Apache-2.0
const {createRequire}=require("node:module");
const {resolve}=require("node:path");
const {readFileSync}=require("node:fs");
async function run(){
  const pkg=resolve(process.argv[2],"node_modules","webr","package.json");
  if (JSON.parse(readFileSync(pkg,"utf8")).version!=="0.6.1") throw Error("webR version");
  const {WebR}=createRequire(pkg)("webr");
  const r=new WebR({interactive:false});
  const calls=readFileSync(0,"utf8");
  if (!/^c\(h\d{2}\(\d+(,\d+)*\)(,h\d{2}\(\d+(,\d+)*\))*\)$/.test(calls.trim())) throw Error("Unexpected test input");
  try{
    await r.init();
    await r.evalRVoid(readFileSync(resolve(__dirname,"rules.R"),"utf8"));
    console.log(await r.evalRString("paste(as.integer("+calls+"),collapse=' ')"));
  }finally{r.close()}
}
run().catch(err=>{console.error(err.message);process.exitCode=1})
