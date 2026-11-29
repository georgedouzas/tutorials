// Serves the site's search index at /search.json.
//
// The index is larger than the 25 MiB per-file limit of Cloudflare Pages, so the publish workflow uploads it to the
// private R2 bucket bound here as SEARCH instead of deploying it with the site. This Function runs on the site's own
// hostnames, so the index sits behind the same Cloudflare Access login as every page.

export async function onRequestGet({ env }) {
  const object = await env.SEARCH.get("search/current.json");
  if (object === null) {
    return new Response("Search index not found", { status: 404 });
  }
  return new Response(object.body, {
    headers: {
      "Content-Type": "application/json",
      "Cache-Control": "private, max-age=300",
      ETag: object.httpEtag,
    },
  });
}
