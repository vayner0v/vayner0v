import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";

const original = JSON.parse(readFileSync(new URL("./event.json", import.meta.url), "utf8"));

function eventId(event) {
  const fields = [0, event.pubkey, event.created_at, event.kind, event.tags, event.content];
  return createHash("sha256").update(JSON.stringify(fields), "utf8").digest("hex");
}

const entries = Object.entries(original).reverse();
const reformatted = JSON.parse(JSON.stringify(Object.fromEntries(entries), null, 4));
const extraSpace = { ...original, content: original.content + " " };
for (const [label, event] of [
  ["原始记录", original],
  ["调整 JSON 排版和字段顺序", reformatted],
  ["正文末尾增加一个空格", extraSpace],
]) {
  const calculated = eventId(event);
  console.log(label, calculated, calculated === original.id ? "与原 ID 一致" : "与原 ID 不同");
}
