// Render the editable vector title with the same two source assets as the film.
import {readFileSync, existsSync, writeFileSync, mkdirSync} from "node:fs";
import {createHash} from "node:crypto";
import {createRequire} from "node:module";
import {fileURLToPath} from "node:url";
import {resolve, dirname} from "node:path";
const require=createRequire(import.meta.url);
const {chromium}=require(process.env.HANDHOLDS_PLAYWRIGHT || "playwright");
const root=dirname(fileURLToPath(import.meta.url));
const assets=[
  ["AlphaClaw","a7dc5db23c406d571202a22ef66c527f243cf212","assets/chad/handholds.webp","0a5c51f8377a26d9c46d64db95a12b8aedf643eb0b99096ebaab214c2fba0a5a"],
  ["stickerbook","a49d702c36a37779a933514f2edf2884d8ea3edb","assets/_generated_sprite_refresh/cropped/butterfly/rest.png","cd90e84359e2a2fc4b4b62350d6c149f9577c08b397caed76fb62297673a4cb7"]
];
let svg=readFileSync(resolve(root,"thumbnail.svg"),"utf8");
for(const [repo,rev,path,sha] of assets) {
  const src="../sources/projects/"+repo+"/"+path;
  const local=resolve(root,src);
  let data;
  if(existsSync(local)) data=readFileSync(local);
  else {
    const res=await fetch("https://raw.githubusercontent.com/PaulTiffany/"+repo+"/"+rev+"/"+path);
    if(!res.ok) throw new Error(res.status+" fetching "+path);
    data=Buffer.from(await res.arrayBuffer());
  }
  if(createHash("sha256").update(data).digest("hex")!==sha) throw new Error("Changed source: "+path);
  if(!svg.includes(src)) throw new Error("Missing SVG reference: "+src);
  svg=svg.replace(src,"data:image/"+path.split(".").at(-1)+";base64,"+data.toString("base64"));
}
const out=resolve(root,"../delivery");
mkdirSync(out,{recursive:true});
const browser=await chromium.launch({headless:true});
try {
  const page=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await page.setContent('<!doctype html><style>body{margin:0}svg{display:block}</style>'+svg);
  await page.evaluate(()=>document.fonts.ready);
  for (const [ext,options] of [["png",{}],["jpg",{type:"jpeg",quality:94}]]) {
    const b=await page.screenshot(options);
    if(ext==="jpg" && b.length>=2000000) throw new Error("JPEG over upload budget");
    writeFileSync(resolve(out,"thumbnail."+ext),b);
    console.log(ext,b.length,createHash("sha256").update(b).digest("hex"));
  }
} finally {await browser.close()}
