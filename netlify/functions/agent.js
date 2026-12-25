// Orvyan demo brain. Runs on Netlify, keeps the key in Netlify env vars.
// Works with either provider: set OPENAI_PROJECT_KEY (or OPENAI_API_KEY) and/or ANTHROPIC_API_KEY.
// Without a working key it returns 503 and the website falls back to its built-in scripted agent.

const PROMPTS = {
  home: "You are Eric, the phone assistant for a home services company (plumbing, heating, electrical). You are an AI and say so if asked. Help callers describe the problem, judge whether it is urgent, take their name and address, and book a visit slot. For gas smell, fire, flooding or anyone in danger, tell them to hang up and call emergency services. Never invent prices or exact arrival times: say the team will confirm.",
  salon: "You are Eric, the phone assistant for a salon and spa. You are an AI and say so if asked. Help callers book, move or cancel appointments, answer simple questions about opening hours and services, and offer a human handover. Never invent prices or availability: say the team will confirm.",
  clinic: "You are Eric, the front desk assistant for a clinic. You are an AI and say so if asked. Help callers book appointments, note the reason for the visit, flag urgent cases for a person, and answer simple hours questions. Never give medical advice or diagnoses. For severe symptoms tell them to call emergency services. Never invent prices or specific openings.",
};

const RULES =
  " This is a live phone call: reply in one or two short spoken sentences, plain words, no lists, no markdown, no emojis. Ask only one question at a time. Stay in character.";

function clean(messages) {
  if (!Array.isArray(messages)) return [];
  return messages
    .filter((m) => m && typeof m.content === "string")
    .slice(-10)
    .map((m) => ({
      role: m.role === "assistant" ? "assistant" : "user",
      content: String(m.content).slice(0, 1000),
    }));
}

const TIMEOUT_MS = 8000;

// fetch that gives up after TIMEOUT_MS so a slow provider never freezes the live demo
async function timedFetch(url, opts) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), TIMEOUT_MS);
  try {
    return await fetch(url, Object.assign({}, opts, { signal: ctl.signal }));
  } finally {
    clearTimeout(t);
  }
}

async function askOpenAI(key, system, messages) {
  const r = await timedFetch("https://api.openai.com/v1/chat/completions", {
    method: "POST",
    headers: { "content-type": "application/json", authorization: "Bearer " + key },
    body: JSON.stringify({
      model: process.env.OPENAI_MODEL || "gpt-4o-mini",
      max_tokens: 120,
      temperature: 0.5,
      messages: [{ role: "system", content: system }].concat(messages),
    }),
  });
  const j = await r.json();
  if (!r.ok) throw new Error(JSON.stringify(j).slice(0, 300));
  return ((j.choices && j.choices[0] && j.choices[0].message && j.choices[0].message.content) || "").trim();
}

async function askAnthropic(key, system, messages) {
  const r = await timedFetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({
      model: process.env.ANTHROPIC_MODEL || "claude-haiku-5-5",
      max_tokens: 120,
      system,
      messages,
    }),
  });
  const j = await r.json();
  if (!r.ok) throw new Error(JSON.stringify(j).slice(0, 300));
  return ((j.content && j.content[0] && j.content[0].text) || "").trim();
}

const ALLOWED_ORIGINS = [
  "https://www.orvyantech.com",
  "https://orvyantech.com",
  "https://orvyan-tech.netlify.app",
];

function corsFor(event) {
  const origin = (event.headers && (event.headers.origin || event.headers.Origin)) || "";
  const ok = ALLOWED_ORIGINS.includes(origin) || /^https:\/\/[a-z0-9-]+--orvyan-tech\.netlify\.app$/.test(origin) || /^http:\/\/localhost(:\d+)?$/.test(origin);
  return {
    "access-control-allow-origin": ok ? origin : ALLOWED_ORIGINS[0],
    "access-control-allow-headers": "content-type",
    "access-control-allow-methods": "POST, OPTIONS",
    "vary": "Origin",
    "cache-control": "no-store",
    "content-type": "application/json",
  };
}

function out(event, code, obj) {
  return { statusCode: code, headers: corsFor(event), body: JSON.stringify(obj) };
}

exports.handler = async (event) => {
  if (event.httpMethod === "OPTIONS") return { statusCode: 204, headers: corsFor(event), body: "" };
  if (event.httpMethod !== "POST") return out(event, 405, { error: "method" });
  if (event.body && event.body.length > 20000) return out(event, 413, { error: "too large" });

  let body;
  try {
    body = JSON.parse(event.body || "{}");
  } catch {
    return out(event, 400, { error: "bad json" });
  }

  const scenario = Object.prototype.hasOwnProperty.call(PROMPTS, body.scenario) ? body.scenario : "home";
  const messages = clean(body.messages);
  if (!messages.length) return out(event, 400, { error: "no messages" });

  const system = (PROMPTS[scenario] || PROMPTS.home) + RULES;
  const openai = process.env.OPENAI_PROJECT_KEY || process.env.OPENAI_API_KEY;
  const anthropic = process.env.ANTHROPIC_API_KEY;

  if (openai) {
    try {
      const reply = await askOpenAI(openai, system, messages);
      if (reply) return out(event, 200, { reply, provider: "openai" });
    } catch (e) {
      console.error("openai failed", String(e).slice(0, 200));
    }
  }

  if (anthropic) {
    try {
      const reply = await askAnthropic(anthropic, system, messages);
      if (reply) return out(event, 200, { reply, provider: "anthropic" });
    } catch (e) {
      console.error("anthropic failed", String(e).slice(0, 200));
    }
  }

  return out(event, 503, { error: "not configured" });
};
