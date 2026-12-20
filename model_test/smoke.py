"""Her model icin think:false (ve qwen icin think:true) tek kisa cagri; hata govdesi gorunur."""
from common import chat, resolve_models
for key, tag in resolve_models().items():
    for think in (False, True):
        if think and key != "qwen35_9b":
            continue
        try:
            r = chat(tag, [{"role": "user", "content": "Tek kelimeyle yanıtla: Türkiye'nin başkenti neresi?"}],
                     think=think, num_predict=400)
            m = r["message"]
            print(key, "think=", think, "| content:", repr(m["content"][:60]),
                  "| thinking_len:", len(m.get("thinking") or ""), "| wall %.1fs" % r["_wall_s"])
        except Exception as e:
            print(key, "think=", think, "HATA:", str(e)[:300])
