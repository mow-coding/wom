// SPDX-License-Identifier: Apache-2.0
// Read local data from stdin. All writes below use webR's in-memory filesystem.
const { createRequire } = require("node:module");
const { resolve } = require("node:path");
const { readFileSync } = require("node:fs");
async function run() {
  if (process.argv.length !== 3) throw Error("Expected npm project directory");
  const pkg = resolve(process.argv[2],"node_modules","webr","package.json");
  const meta = JSON.parse(readFileSync(pkg, "utf8"));
  if (meta.name !== "webr" || meta.version !== "0.6.1") throw Error("Expected webR 0.6.1");
  const { WebR } = createRequire(pkg)("webr");
  const input = readFileSync(0);
  const session = new WebR({interactive:false});
  try {
    await session.init();
    console.error("Node",process.versions.node,"webR",meta.version,await session.evalRString("R.version.string"));
    await session.FS.writeFile("inputs.tsv",new Uint8Array(input));
    await session.FS.writeFile("contrasts.R",new Uint8Array(readFileSync(resolve(__dirname,"contrasts.R"))));
    await session.evalRVoid("source('contrasts.R')");
    console.log(await session.evalRString("result_text"));
  } finally { session.close(); }
}
run().catch(error=>{console.error(error);process.exitCode=1;});
