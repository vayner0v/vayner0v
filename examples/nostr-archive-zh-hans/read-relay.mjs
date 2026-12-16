import { readFileSync } from "node:fs";
import { isDeepStrictEqual } from "node:util";

const archive = JSON.parse(readFileSync(new URL("./event.json", import.meta.url), "utf8"));
const relay = "wss://relay.primal.net";
const subscription = "archive-lookup";
const fields = ["id", "pubkey", "created_at", "kind", "tags", "content", "sig"];

console.log(new Date().toISOString(), relay, archive.id);
const socket = new WebSocket(relay);
const result = await new Promise((resolve) => {
  const timeout = setTimeout(() => finish(2, "查询超时，结果未定。"), 12_000);

  function finish(code, message) {
    clearTimeout(timeout);
    resolve({ code, message });
  }

  socket.addEventListener("open", () => {
    socket.send(JSON.stringify(["REQ", subscription, { ids: [archive.id], limit: 1 }]));
  });
  socket.addEventListener("message", ({ data }) => {
    let frame;
    try {
      frame = JSON.parse(data);
    } catch {
      return finish(2, "中继站返回的数据无法解析，结果未定。");
    }
    if (!Array.isArray(frame)) return finish(2, "中继站返回的格式有误，结果未定。");
    const [type, id, event] = frame;
    if (id !== subscription) return;

    if (type === "EVENT") {
      const matches = fields.every((field) => isDeepStrictEqual(event?.[field], archive[field]));
      if (matches) return finish(0, "已取回这条笔记，七个字段均与归档样本一致。");
      return finish(3, "收到了事件，但与归档样本不一致。");
    }
    if (type === "EOSE") return finish(1, "本次查询已读完历史记录。这个中继站没有返回这条笔记。");
    if (type === "CLOSED") return finish(2, "中继站提前结束了查询，结果未定。");
  });
  socket.addEventListener("error", () => finish(2, "连接出错，结果未定。"));
  socket.addEventListener("close", () => finish(2, "连接已断开，结果未定。"));
});

socket.close();
console.log(result.message);
process.exitCode = result.code;
