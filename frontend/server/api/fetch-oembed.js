export default defineEventHandler(async (event) => {
  const query = getQuery(event); // Get query parameters
  const url = query.url;

  if (!url) {
    return { error: "Missing 'url' parameter" };
  }

  try {
    const response = await $fetch(`https://publish.twitter.com/oembed`, {
      params: {
        url,
        omit_script: true,
      },
    });

    return response; // Return the oEmbed response to the client
  } catch (error) {
    console.error("Error fetching Twitter oEmbed:", error);
    return { error: "Failed to fetch embed data" };
  }
});
