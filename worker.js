export default {
  async fetch(request) {
    const url = new URL(request.url);
    const cors = {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET, OPTIONS",
      "Content-Type": "application/json; charset=utf-8"
    };
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: cors });
    }
    try {
      if (url.pathname === "/health") {
        return new Response(JSON.stringify({ status: "ok", service: "civic-pulse", ts: new Date().toISOString() }), { headers: cors });
      }
      if (url.pathname === "/climate") {
        const lat = url.searchParams.get("lat") || "38.9072";
        const lon = url.searchParams.get("lon") || "-77.0369";
        const api = `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(lat)}&longitude=${encodeURIComponent(lon)}&current=temperature_2m,wind_speed_10m,precipitation&timezone=UTC`;
        const r = await fetch(api);
        const data = await r.json();
        return new Response(JSON.stringify({ source: "open-meteo", latitude: data.latitude, longitude: data.longitude, current: data.current, units: data.current_units }), { headers: cors });
      }
      if (url.pathname === "/gov") {
        const q = url.searchParams.get("q") || "climate";
        const api = `https://www.federalregister.gov/api/v1/documents.json?per_page=5&conditions[term]=${encodeURIComponent(q)}`;
        const r = await fetch(api, { headers: { "Accept": "application/json" } });
        const data = await r.json();
        const docs = (data.results || []).map(d => ({
          document_number: d.document_number,
          title: d.title,
          type: d.type,
          publication_date: d.publication_date,
          html_url: d.html_url
        }));
        return new Response(JSON.stringify({ source: "federal-register", query: q, count: data.count, results: docs }), { headers: cors });
      }
      return new Response(JSON.stringify({
        name: "civic-pulse",
        description: "Live public climate (Open-Meteo) & open-government (US Federal Register) aggregator",
        endpoints: ["/health", "/climate?lat=38.9072&lon=-77.0369", "/gov?q=climate"]
      }), { headers: cors });
    } catch (err) {
      return new Response(JSON.stringify({ error: err.message }), { status: 500, headers: cors });
    }
  }
};
