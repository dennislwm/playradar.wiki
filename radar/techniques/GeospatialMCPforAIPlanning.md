---
title: Geospatial MCP for AI Planning
radar_quadrant: Techniques
radar_ring: Assess
---

# Geospatial MCP for AI Planning

AI assistants can draft itineraries, suggest attractions, and estimate budgets -- but they cannot reason about physical space. Ask Claude how long it takes to get from the hotel to the museum, and it will guess. Ask it to order five stops efficiently, and it will hallucinate travel times. This technique connects Claude to a live maps service via MCP, replacing guesses with real API data.

## The Problem

Planning a day out with Claude produces a plausible-looking list of places. It falls apart the moment geography matters. Map UIs like Google Maps use JavaScript that Claude cannot parse via web fetch. Without an API connection, Claude has no access to real distances, travel durations, place ratings, or opening hours. Time estimates come from training data -- often wrong, always unverifiable.

## What This Technique Does

An MCP server acts as a bridge between Claude and a maps API. Claude calls the server's tools mid-conversation -- geocoding an address, querying travel time between two points, or finding restaurants near a location -- and reasons over the structured response. The user never leaves the conversation.

## What It Enables

- Stop sequencing: Claude calculates travel time between all stops and proposes the most efficient visit order.
- Realistic ETAs: driving, walking, and transit times from live routing data, not estimates.
- Place discovery: find restaurants, attractions, or services near any point in the itinerary.
- Contextual details: opening hours, ratings, and price levels surfaced without tab-switching.
- Multi-city awareness: correct local times and time zone offsets for trips spanning regions.

## Implementation Paths

This technique can be applied at two levels depending on how much planning infrastructure the user wants.

### Lightweight Query Path

The minimal implementation: a single MCP server that gives Claude access to a maps API. Claude answers spatial questions mid-conversation -- distances, ETAs, nearby places -- without the user setting up additional infrastructure.

[Google Maps Platform][gmaps] community MCP servers expose up to six tools: place search, place details, nearby search, directions, geocoding, and reverse geocoding. A Google Maps API key is required. [Free OpenStreetMap alternatives][osm-mcp] exist but are early-stage with limited maintenance and no stable releases.

This path fixes the core pain point: Claude stops guessing and starts querying real data.

### Full-Stack Planning Path

The heavier implementation: a self-hosted trip planning application with a [built-in MCP server][trek]. Claude connects via OAuth 2.1 over HTTP transport and manages the trip programmatically -- creating days, adding stops, querying itinerary structure -- without the user opening a browser. The user can optionally open the application to see the map and itinerary rendered visually, with Claude's changes already reflected.

A self-hosted trip planner can expose 150+ tools covering trip management, place discovery, budgets, and packing lists. It runs in Docker on localhost and supports machine clients with no browser login -- the mode recommended for AI agents.

This path goes beyond fixing the pain point: Claude becomes an agent managing a persistent, structured trip plan rather than answering one-off queries.

## What It Does Not Solve Yet

- Real-time traffic data requires a paid maps tier. Free [OpenStreetMap][osrm] routing calculates ETAs from speed limits only, with no live congestion data.
- Free OpenStreetMap MCP options (openstreetmap-mcp and [osmaps-mcp][osmaps]) are early-stage community projects. openstreetmap-mcp has 5 commits and no releases; osmaps-mcp exposes a single routing tool with 1 star and no recent activity.
- The [official Google Maps MCP server][mcp-repo] in the Anthropic reference repository has been archived. Community forks exist but carry no Anthropic endorsement and limited adoption.
- [Google's pricing update (March 2025)][pricing] replaced the previous $200/month credit with free monthly call limits per SKU. The [Directions and Distance Matrix APIs][faq] are classified as Legacy SKUs -- their eligibility for the free monthly threshold is not confirmed in Google's documentation.
- The full-stack path requires Docker, a correctly set APP_URL environment variable, enabling the MCP addon in the Admin Panel, and registering an OAuth client -- four sequential steps before the first Claude connection works.

## Radar Assessment

Placed at Assess. The pain point is confirmed from first-hand itinerary planning experience: Claude cannot parse JavaScript-rendered map UIs, and training-data time estimates are unreliable. The architecture is sound -- MCP servers for Google Maps Platform and OpenStreetMap both exist and expose the right primitives. The technique has not been validated end-to-end in a production planning session. Trial requires a working implementation confirmed against a real itinerary.

## References

[osrm]: https://project-osrm.org
[osm-mcp]: https://github.com/adelie-ai/openstreetmap-mcp
[osmaps]: https://github.com/dodbrian/osmaps-mcp
[mcp-repo]: https://github.com/modelcontextprotocol/servers
[gmaps]: https://github.com/arthurkatcher/google-maps-mcp
[pricing]: https://mapsplatform.google.com/pricing/
[faq]: https://developers.google.com/maps/billing-and-pricing/faq
[trek]: https://github.com/mauriceboe/TREK
