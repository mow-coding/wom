// SPDX-License-Identifier: Apache-2.0
// Node's Windows ESM loader accepts a file URL for a drive-letter path.
// webR 0.6.1 resolves the worker's R.js import to an absolute Windows path.
// This hook is scoped to that exact import in our worker; no files are patched.
const { registerHooks } = require("node:module");
const { isAbsolute, basename } = require("node:path");
const { pathToFileURL } = require("node:url");
if (process.platform === "win32") {
  registerHooks({
    resolve(specifier, context, next) {
      if (isAbsolute(specifier) && basename(specifier) === "R.js" &&
          context.parentURL?.endsWith("/webr-worker.js")) {
        specifier = pathToFileURL(specifier).href;
      }
      return next(specifier,context);
    }
  });
}
