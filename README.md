# TheRoutePlanner
Fixing a problem with route planners.

[The Route Planner(Google Maps)](https://anraza-valtieri.github.io/TheRoutePlanner/route-planner.html)

[The Route Planner(Experimental Apple Maps)](https://anraza-valtieri.github.io/TheRoutePlanner/apple/route-planner.html)

# Overview
A mobile-friendly, interactive road route planning website built using Apple Maps and MapKit JS, integrating Apple Maps' Look Around feature to provide both a geographical map view and a street-level perspective of the planned route.

  The website allows users to create, customise, save, edit and share custom driving routes. Users can also attach notes to individual stops, making it useful for planning road trips, driving routes, convoy movements or sightseeing journeys.

# Core Features
A. Interactive Map and Route Creation
- Display an interactive Apple Maps map.
- Allow users to tap anywhere on the map to add a new stop.
- Automatically connect stops in the order they are added.
- Snap routes to actual roads using Apple Maps Directions services.
- Display the complete route with numbered stop markers.
- Allow users to undo the last stop or clear the entire route.
- Maintain the current map zoom and position when adding new stops.
- Automatically frame the complete route when opening a shared route.

B. Integrated Look Around (Street View)
- Display Apple Maps Look Around alongside the route map.
- Show the street-level imagery corresponding to the currently selected stop.
- Allow users to navigate between stops using previous/next controls or a slider.
- Display the selected stop number and its viewing direction.
- Show a direction indicator on the map for each stop.
- Allow users to save individual viewing directions for each stop.
- Handle locations where Look Around imagery is unavailable.

C. Individual Stop Notes
- Allow users to add a personalised note to every stop.
- Support up to 300 characters per stop.
- Display the note when its corresponding stop is selected.
- Save notes together with the route.
- Include notes when sharing routes.
Examples:
- Stop 1: Starting point / Meet-up location.
- Stop 2: Turn into the side road.
- Stop 3: Look out for the petrol station.
- Stop 4: Final destination.

D. Route Saving and Management
- Save customised routes locally in the browser.
- Allow users to view their previously saved routes.
- Load saved routes for viewing or further editing.
- Update existing routes.
- Delete unwanted routes.
- Preserve stop coordinates, notes and viewing directions.
Current limitation
 Routes are saved locally on the device and browser. There is currently no cross-device synchronisation or user account system.
 
E. Route Sharing
- Generate a unique shareable URL containing the route information.
- Encode the following information into the URL:
  - Stop coordinates and sequence.
  - Individual stop notes.
  - Saved viewing directions.
- Display the generated URL in an on-screen dialog.
- Allow users to copy the URL manually.
- Recipients can open the link to view the complete route without having to recreate it.
The sharing mechanism does not require users to create an account or store routes on a central server.

F. Route Optimisation
The website incorporates several optimisations to reduce unnecessary Apple Maps API requests.
- Route snapping is performed between consecutive stops rather than recalculating the entire route.
- Previously calculated road sections are cached in memory.
- Existing road sections are reused when adding, undoing or removing stops.
- Failed routing requests are retried once.
- The existing route remains visible while new road sections are being calculated.
This reduces unnecessary routing requests and improves responsiveness.

# User Interface and Experience
The website is designed to work on both desktop and mobile devices.

Map View
Interactive map displaying the route, numbered stops and individual viewing-direction indicators.

Look Around View
Street-level imagery showing the surroundings of the selected stop.

Stop Controls
Navigate between stops, view individual notes and manage route information.

On mobile:
- Map and Look Around are arranged vertically.
- Controls are designed for touch interaction.
- The interface adapts to narrower screens.
- Users can plan and review routes directly from their phones.
On desktop:
- Map and Look Around can be displayed side by side.
- More screen space is available for route editing and navigation.

# Technical Architecture
| Component | Technology |
| ----------- | ----------- |
| Map provider | Apple Maps |
| Map integration | MapKit JS |
| Street-level imagery | Apple Look Around |
| Road routing | MapKit JS Directions |
| Route storage | Browser Local Storage |
| Route sharing | URL-based encoding |
| Hosting | Static web hosting |
| Platform | Web browser (desktop/mobile) |


# Typical User Workflow
1. Create a new route
   
   Open the map and tap locations to add stops in the desired sequence.
2. Generate the road route
   
   The website automatically calculates the road-following route between consecutive stops.
3. Review the surroundings
   
   Select individual stops to view their corresponding Apple Look Around imagery.
4. Customise stops
   
   Add notes and adjust the saved viewing direction indicators.
5. Save the route
   
   Store the route locally for future access and editing.
6. Share the route
   
   Generate a shareable URL, copy it and send it through WhatsApp, Telegram, SMS or other messaging platforms.
7. Open a shared route
   
   Recipients open the URL and see the route, stops, notes and viewing directions.
6. Potential Future Enhancements
