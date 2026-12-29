# XC Core: Privacy Policy and Terms of Service

Effective date: 29 December 2026

---

## Privacy Policy

### In short

- XC Core has **no accounts, no analytics, no advertising and no
  tracking**. We don't sell or share data about you.
- **Your flights, your location and your settings stay on your phone**,
  apart from what *What leaves your phone* below lists. We have no
  server that receives them. **When you claim a flight on
  XContest**, its IGC file and your XContest login go to XContest, over
  an encrypted connection (HTTPS); see *Claiming a flight on XContest*
  below.
- The app **downloads maps and terrain** from the providers listed below.
  Like any website, they see your internet address (IP address) and which
  map area is asked for. Terrain is also downloaded by itself where you
  are, so the terrain server learns roughly where you are (you can switch
  this off).
- **Satellite maps**, only if you choose them, come from Esri, which sees
  your IP address and which map area is asked for.
- **My Sites' wind forecasts:** for each flying site you save, the app
  sends the site's coordinates to Open-Meteo to get its forecast; nothing
  else, and no account.
- **Sharing a site** (since 1.0.16) happens only when you tap Share this
  site: a file with only that site's name, position and settings goes to
  the app you choose; XC Core itself sends nothing.
- **Your watch** (Apple Watch with an iPhone, a Wear OS watch with an
  Android phone), only if you install XC Core's watch app: the flight's
  numbers, your route and settings go between your phone and your watch
  over the phone's own watch connection, and your watch's flights come
  back to your phone. Nothing is sent to us.
- **Heart rate** (since 1.0.22), only if you switch on **Record heart
  rate from the watch** (off by default): your Apple Watch or Wear OS
  watch reads your heart rate during a recorded flight. It is kept only
  on your watch and your phone, in that flight's IGC file, and leaves
  them only in the IGC files you choose to share. It is **never sent to
  us**, and nothing is written to Apple Health.
- **Mesh chat** (Google Play and iPhone, in the versions of the app that
  have it; off by default) lets pilots nearby talk and see each other on
  the map, straight from phone to phone over Bluetooth. While it is on,
  XC Core phones near you get the name you chose, your position and
  height, and what you say. Nothing of it goes to us or to any server.
  Only for Mesh chat does the app use the **microphone** and the
  **camera**; see *Mesh chat* below.
- **3D replay videos** (since 1.0.22) are made on your phone; for them
  the app downloads the terrain of the flight's area (in newer versions from
  Mapterhorn, which it asks you about first) and, for the Topo look, the
  topo map (see *What leaves your phone*). The video leaves your phone
  only when you save or share it.
- **Update check:** the app fetches a small version file from xccore.uk
  and asks the store it came from (Google Play, the App Store, or the
  version file for AppGallery) whether a newer version is out; **only
  version numbers are fetched, nothing about you is sent.**
- **The app is free to download, with no ads and no account. Some parts
  of it will be paid later:** XC mode, satellite maps, My Sites, heart
  rate from the watch, the 3D replay video and the watch apps are free
  for a limited time and will become paid features.

### Who is responsible

XC Core is made by Tarek Lasheen, Rehab City, Egypt ("we", "us").
Contact: the contact form at https://xccore.uk/contact/.

### What the app uses on your phone, and why

All of this is processed **on your phone only** and never sent to us.

- **Precise location (GPS):** your position, speed and height for the
  vario, the map, the flight statistics, the thermal analysis and the
  voice coach, takeoff and landing detection, and the low-height warning.
  The app uses your location while its flight screen is open, also with
  the screen off or locked so the vario and the recording go on in your
  pocket: on Android a notification shows it ("XC Core is running" or
  "Recording flight"), on iPhone the location sign does. It does not use
  your location once the app is closed, except on Android while a flight
  is being recorded (see "Your choices"), and asks for no permission to
  use it in the background.
- **Motion and pressure sensors** (barometer, accelerometer, gyroscope, at
  a high rate): the vario's climb and sink. On iPhone, iOS asks for
  "Motion & Fitness" before the barometer can be read.
- **Bluetooth** (only if you use an external vario, Menu → Settings → Sensors and devices →
  Bluetooth vario and GPS): the app searches for Bluetooth instruments
  nearby and shows their names, connects to the one you choose, and reads
  what it sends: pressure, climb, temperature, battery and, if it has
  one, its GPS position. These are used like the phone's own sensors. On
  Android 12 and later the app asks for the "Nearby devices" permission
  when you search, on iPhone for "Bluetooth"; it never uses the search to
  find where you are. On iPhone only Bluetooth Low Energy instruments can
  be used.
- **Your watch** (only if you use XC Core's watch app; Menu → Settings →
  Sensors and devices → Watches): an **Apple Watch** with an iPhone, a
  **Wear OS watch** with an Android phone (the Google Play version), and
  a **Huawei watch** with an Android phone (the AppGallery version, since
  1.0.24). What passes between phone and watch, and how, is
  under *What leaves your phone* below. On the watch, XC Core's watch app
  uses the watch's GPS, barometer and motion sensors for the vario, the
  heights and the recording, as the phone app uses the phone's. On an
  Apple Watch it starts a workout while a flight is recorded, so the
  watch keeps running with your wrist down; for this watchOS asks for
  permission to save workouts, but **no workout is saved to Health**.
- **Heart rate** (since 1.0.22; only if you switch on Menu → Settings →
  Sensors and devices → **Record heart rate from the watch**, off by
  default): on an Apple Watch, XC Core asks HealthKit for permission to
  **read heart rate only**, and reads it from its flight workout while a
  flight is recorded; it reads no other health data and writes nothing
  to Health. On a Wear OS watch, it asks for the body sensors permission
  and reads the watch's heart-rate sensor while a flight is recorded.
  The watch shows it, writes it into the flight's IGC file on the watch
  and sends it to your phone over the watch connection, where it is
  shown on the flight screen and written into the phone's IGC file and
  the flight log (heart-rate graph, maximum and average). With the
  switch off nothing is read, sent or stored. It is never sent to us.
  Huawei watches: not used for heart rate; XC Core asks Huawei for basic
  device information only and reads no health data from a Huawei watch.
- **Sound and headsets:** the app plays the vario's beeps, warnings and
  spoken calls. It checks whether a headset is connected (its type and
  name) to choose the volume for a headset or the phone's speaker, and it
  reads the headset's button while the app is in use. The app uses the
  microphone only for Mesh chat (see below).
- **Microphone** (only for Mesh chat; the AppGallery version never uses
  it): it is on only while XC Core is on the screen, and only for the few
  seconds after you press the M button (you choose how many, 5 at most,
  and a moment for the beep before), while you have switched hands-free
  on and somebody is in range, or while you use "Train my voice". In
  hands-free the app listens for speech and sends a message when it hears
  you; wind or another voice may set it off. Training keeps a few loudness
  numbers, never the sound. The microphone is never on in the background,
  and with Mesh chat off only while you use "Train my voice".
- **Camera** (only for Mesh chat; never in the AppGallery version): only
  when you tap "Scan a code", to read a channel's QR code on the phone. No
  picture is kept or sent.
- **Bluetooth for Mesh chat:** while Mesh chat is on, the app looks for
  other XC Core phones and lets them find yours. The signal that does this
  says only that a phone is using Mesh chat; the app puts no name and no
  position in it.
- **Speech:** the calls are spoken by your phone's own text-to-speech
  engine (on iPhone, Apple's voices on the phone). The app prefers a voice stored on the phone. If the engine uses
  an online voice instead, the text of each call (for example "Tighten.")
  is sent to the engine's provider under that provider's privacy policy.
- **Battery and temperature:** for the "battery low" and "phone too hot"
  warnings, and (Android) whether the phone's battery optimisation
  applies to XC Core, so the app can tell you if the phone may close it
  with the screen off.
- **Notifications** (Android): a silent notification while XC Core runs
  with the screen off and while a flight is recorded, on the lock screen
  too. My Sites' wind alerts (since 1.0.21) are set on the phone for an
  evening time between 18:00 and 21:00 and shown by the phone itself
  then (on Android also after a restart, which is why the app asks to
  run at start-up); nothing goes through a push service.
- **Network state** (since 1.0.21): whether the phone is on Wi-Fi or
  mobile data, so a site's offline map is downloaded on Wi-Fi only
  (unless you allow mobile data). Only on the phone; nothing is sent.
- **Brightness** (Android and iPhone), **Do Not Disturb and volume**
  (Android only; iOS lets no app change them, so on iPhone the app
  reminds you to switch on a Focus and turn the volume up): while a flight is
  recorded, XC Core can set the screen to full brightness, switch on Do
  Not Disturb (only if you allow it in the phone's Do Not Disturb access
  settings) and turn the media volume up, and puts back what it changed
  afterwards. It reads whether Do Not Disturb is on and its settings for
  media, only to decide this; nothing leaves the phone.
- **Files you choose:** a flight file (IGC) you open for a replay, and a
  screen layout file you import, are read on the phone. A layout file you
  share holds only where the readings sit on the screen; it goes only
  where you send it.
- **Your photos** (only when you tap "Save to Photos" on a route badge,
  or "Save to gallery" on a 3D replay video): the app adds the picture or
  the video to your phone's gallery (on Android in Pictures › XC Core or
  Movies › XC Core; on iPhone it asks you first). It never reads or
  changes your other photos.
- **3D replay videos** (since 1.0.22): made on your phone from an IGC
  file (one of your flights, or a file you open or share into XC Core
  from another app), frame by frame with the phone's own video encoder.
  The file is read only to make the video; a heartbeat sound, if you
  choose it, is generated from the file's heart rate. The video stays in
  the app's temporary files until you save it or share it with the app
  you choose; XC Core sends it nowhere itself.

### What is stored on your phone

- The app's own log (since version 1.0.11): what happened while the app
  ran, for problem reports: sensor rates, errors and crashes, the coach's
  calls, the watch link's and the external vario's states, when
  recordings start and end. Bluetooth and e-mail addresses are removed
  and positions cut to about 100 m before a line is written. It is kept
  in the app's private files, at most about 1 MB (the oldest lines are
  dropped), and leaves the phone only in a problem report you send.
- Your settings, including your screen layouts, your glider's polar,
  a landing point if you set one (a place on the map you choose, used
  for the glide to it), the app's language if you choose one (Menu →
  Settings → Language; otherwise the app follows your phone's language),
  and each watch's "Cycle screens" choice.
- What you enter under Pilot & equipment, all of it optional: your name,
  country and licence number, your wing, paramotor and engine, the
  engine's hours, maintenance notes and dates, and your reserve's last
  repack. Your name, your wing's make, model, size and class are written
  into each new flight file (IGC), as flight files usually carry them, so
  they leave your phone only inside a flight file you choose to share.
- Flights recorded on your watch, if you use one: saved in the flight
  log like your other flights once they come to the phone.
- The Thermals and Skyways overlay tiles you have looked at (since
  1.0.24, only with an overlay on), so they show again quickly: kept at
  most 30 days, then deleted.
- The external vario you chose, if any: its name and the phone's
  identifier for it, so the app connects to it again. While it is in use,
  its make and model (only for instruments the app knows, otherwise
  "Bluetooth vario") are written into your flight files (IGC), never its
  name or identifier.
- A waypoint route, if you enter one: the positions you type or paste,
  the names you give them, and the routes you save by name. With each
  flight that flew a route, which waypoints were reached or skipped and
  when, and the track drawn on its badge. The flight file (IGC) gets a
  comment line for each waypoint reached or skipped (its number and the
  time, not its name).
- Map areas and terrain you download for use without a mobile signal.
- My Sites (since version 1.0.14), if you save sites: each site's name,
  place on the map and the conditions you set (wind direction, speeds,
  gusts, rain, daylight, flying window, alerts, preferred); each site's
  last forecast with the time it was fetched; and the days you were
  alerted about, and when each site's forecast was last checked. Since
  version 1.0.21 also each site's offline map: the topo map and terrain
  around it, kept as an offline area named after the site, with the
  radius you chose. The sites are in Menu → Flights and export → Import &
  export settings; the forecasts, alert days and offline maps are not.
  Alerts are notifications made on the phone itself; nothing is sent to
  us or through a push service.
- A shared site file you add to My Sites (since version 1.0.16) is kept
  as one of your sites, like a site you made yourself.
- Files opened or shared with XC Core (since version 1.0.17): so that a
  site file or an IGC flight file from a chat or mail app opens even when
  that app drops its name or type, your phone lists XC Core for files of
  any type. XC Core reads a file only when you choose it there, and
  checks whether it is an XC Core site or an IGC flight file (since
  1.0.23). An IGC flight file is added to your flight log, marked
  "Imported", exactly as it came; a site is kept only if you then add
  it; anything else is not kept.
- Your flight recordings (IGC files) and flight log: every flight
  recorded, with the names you give takeoff sites, and the IGC files you
  import (since 1.0.23: Import IGC in the flight log, or a file opened
  with XC Core), kept unchanged with the name of the logger that wrote
  them. Delete a flight and its file goes.
- A raw sensor log, only if you switch it on (Menu → Settings → Sensors and devices →
  Phone sensors), and a replay flag log, only if you use the flag button in a
  replay.
- Mesh chat, if you use it: the name you chose, your private channel's
  name and password, your key for each channel, the pilots you blocked and
  your talk settings, in the phone's secure storage and in no backup or
  settings export. Voice messages in General are not saved. In a private
  channel, the messages sent while you record a flight are saved with that
  flight, but only those of pilots who ticked "My messages may be saved";
  yours only if you ticked it. They are saved with the channel's name and
  the names of the pilots who spoke, in the app's own files, not in the
  IGC file or the flights folder, and go when you delete the flight (when
  another saved flight covers the same time, once that is deleted too).
  The channel's password and keys are not among them. Android's cloud
  backup leaves the messages and these names out; a backup of your iPhone
  includes them, and so does the move of your apps to a new phone
  (Android 12 or later).
  Any other message is gone after about 20 seconds, except that up to 8
  wait in memory during a phone call. Other pilots' positions are shown for at most
  2 minutes after the last one and are written to no file.
- The last version file of the update check, and when it was checked.
- Heart rate (only with Record heart rate from the watch on): in the
  IGC files of the flights recorded with it, and the flight log's graph
  made from them.

They stay on your phone until you delete them or uninstall the app.

**The flights folder (since 1.0.23, on by default):** XC Core also saves
every flight as a plain IGC file in a folder outside the app, so your
flights survive deleting the app. On Android this is Documents/XC
Core/Flights on your phone. On an iPhone it is iCloud Drive/XC
Core/Flights, or a folder you pick. In the same folder it keeps one file,
"XC Core backup.json", with your settings, pilot and wing details, My
Sites, routes and layouts. **It never holds a password or your XContest
login.** XC Core sends nothing anywhere for this. A folder in iCloud Drive
or another cloud you pick is synced by Apple or that provider under their
own privacy policy; we have no access to it. These files stay when XC Core
is deleted, and are yours to keep or delete. When you delete a flight in
the app, it asks whether to delete the folder's copy too. After
reinstalling, XC Core offers to restore from the folder; on Android you
pick the folder once. You can switch it off in Menu → Flights and export
→ Flights folder.

### What is stored on your watch

If you use XC Core's watch app (Apple Watch or Wear OS), it keeps on the
watch, in its own storage:

- the setup your phone sends it for flying with the phone away: your
  route and landing point, your wing's name and polar, the pilot's name
  and the other IGC header details you entered (second pilot, the wing's
  registration, competition id and class), the flight mode, the voice
  coach's settings, the app's language, and the terrain heights for the
  area you fly in;
- the **"Cycle screens" choice**: after Hold to start the watch asks
  whether its screens should change by themselves during the flight (every
  5, 10, 15 or 30 seconds, or stay on one screen). The answer is kept on
  the watch for the next flight and sent to your phone, where you can
  change it (Menu → Settings → Sensors and devices, under the watch);
- the map tiles its map page loaded (since 1.0.20), so the map shows
  again without a connection; they are replaced as the cache fills;
- the flights it records (IGC files: positions, times and altitudes, your
  heart rate if Record heart rate from the watch is on, and the pilot's
  name and wing in the header) until you delete them from
  the watch, which it allows once they are saved on your phone;
- on an Apple Watch, a short diagnostic log of the watch app's own
  events (start, end, the workout's states, errors; no positions), sent
  to the phone's log.

They stay on the watch until they are replaced, deleted, or you uninstall
the watch app.

**Android backup:** if backup is switched on for your phone and it has
Google's backup (phones with Google services), Android
copies XC Core's settings and your flight data (your flight recordings and
flight log) to the backup in **your own Google account**, so they come
back when you move to a new phone. Downloaded maps and terrain and the raw
sensor log are left out; download them again on the new phone. Google
keeps the backup under its own privacy policy; we have no access to it.
You can switch backup off in your phone's settings. A phone without
Google services (for example a Huawei phone with XC Core from
AppGallery) has no such backup for XC Core: share your flights to keep a
copy.

**iPhone backup:** if iCloud Backup is on, or you back your iPhone up to
a computer, iOS includes XC Core's settings and flight data in that
backup, as for any app, under Apple's privacy policy; we have no access
to it. A remembered XContest login is kept in the iPhone's Keychain,
only on this device.

### What leaves your phone

- **Map tiles**, from the map style you choose:
  [OpenTopoMap](https://opentopomap.org/about) or
  [OpenStreetMap](https://wiki.osmfoundation.org/wiki/Privacy_Policy)
  (OpenStreetMap Foundation). Each request contains your IP address, the
  app's name and the map tile asked for, which shows roughly which area
  you are looking at, usually near where you are. Your watch's map page
  (since 1.0.20) asks the same map provider for the tiles around you,
  through its own or the phone's connection, with the same details.
- **Satellite maps**, only if you choose them (Menu → Settings → Screen
  layout → Map → Map type): the pictures come from Esri (ArcGIS World
  Imagery) over HTTPS. Each request contains your IP address, the app's
  name, XC Core's own key and the map tile asked for, which shows which
  area you are looking at, often where you are (the closer you zoom, the
  more exactly). They are never downloaded for offline use; like other
  map tiles, the ones you have looked at may stay for a while in the
  app's cache on your phone.
- **Thermals and Skyways overlays** (since 1.0.24), only if you switch
  them on (Menu → Settings → Screen layout → Map → Overlays; both off by
  default): tiles from [thermal.kk7.ch](https://thermal.kk7.ch), drawn
  over the map. It receives map tile requests only, like the map
  providers above: your IP address, the app's name and the tile asked
  for, which shows roughly which area you are looking at. **No personal
  data is sent.** Only the tiles on your screen are asked for; they are
  never downloaded for offline use, for My Sites, for 3D videos or for
  your watch.
- **Offline maps of your sites** (My Sites, since 1.0.21): after you save
  a site, the OpenTopoMap tiles and the terrain within 5 km of it (10,
  20, 30 or 50 km if you choose) are downloaded once, on Wi-Fi unless you
  allow mobile data, and again only if the site moves or you choose a
  larger radius. Those servers see your IP address and the area around
  the site, as for any map area you download. OpenStreetMap's own tiles
  and satellite pictures are never downloaded for this.
- **Terrain heights**, from the
  [Terrain Tiles open dataset](https://registry.opendata.aws/terrain-tiles/)
  on Amazon Web Services: when you download terrain for an area, and by
  itself when the flight screen gets a GPS position where your phone has
  no terrain yet (the area of one degree of latitude and longitude, about
  110 km across, that you are in; switch this off in Menu → Settings → Offline areas →
  Download terrain automatically). Each request contains your
  IP address and the area downloaded, so the terrain server learns
  roughly where you are: which area of one degree, not your position.
- **Terrain and map for 3D replay videos** (since 1.0.22): when the
  flight's area isn't on your phone yet, the app downloads it. In newer
  versions of the app the terrain comes from
  [Mapterhorn](https://mapterhorn.com/privacy-policy/)
  (tiles.mapterhorn.com, over HTTPS): XC Core says so and asks before the
  first download, and Mapterhorn keeps a log of each request (your IP
  address and the tiles of the flight's area) for up to 30 days. The
  tiles stay on your phone, so the same area isn't asked for again. With
  the Topo look, the OpenTopoMap tiles and SRTM terrain of the area (plus
  a margin) are also downloaded from the same servers as Offline areas,
  and listed there, where you can delete them. Downloads start by
  themselves on Wi-Fi; on mobile data only when you tap Download or make
  the video. Those servers see your IP address and the area asked for,
  that is roughly where the flight was. Satellite pictures are never
  downloaded for videos.
- **Update check:** when the app starts and each time it comes back to
  the screen on the ground (never in flight), it downloads a small
  version file and its signature from xccore.uk (`version.json`), which
  says the newest and the oldest allowed version of XC Core, and (since
  1.0.23) asks the store the app came from whether a newer version is
  available to this phone: in the Google Play version, Google Play's own
  in-app update service on the phone; on the iPhone, Apple's public
  lookup (itunes.apple.com) with XC Core's identifier and the country of
  your App Store; in the AppGallery version, the version file only. A
  newer version found is shown once; from the next start the app asks you
  to update before it can be used (your flight log stays open). **Only
  version numbers are fetched: nothing about you, your phone or your
  flights is sent.** The website's host and Apple see your IP address, as
  with any web request. To update, the app opens the store it came from:
  Google Play (its in-app update) in the Google Play version, XC Core's
  page in AppGallery in the AppGallery version, the App Store on iPhone.
- **Wind forecasts for My Sites**, only for the sites you save: the
  site's latitude and longitude (rounded to about 10 m) go to
  [Open-Meteo](https://open-meteo.com/en/terms) (api.open-meteo.com,
  over HTTPS) with the list of weather models and values asked for. This
  happens when the app opens or comes back to the screen and when you
  open My Sites (at most once an hour per site, unless you tap Refresh),
  and, when a site's alerts are on, in the background a few times a day
  (on iPhone, when iOS lets it run). Open-Meteo sees your IP address, as
  with any web request, and the site's coordinates, which may be near
  where you live or fly; nothing else: no name, no account, no
  identifier. Open-Meteo's terms and privacy policy apply to what it
  receives.
- **Sharing a site** (My Sites, since 1.0.16), only when you tap Share
  this site: the app makes a file, "<site name>.tarek", and hands it to
  the app you choose in your phone's share menu (a chat or mail app, for
  example); XC Core sends nothing itself. The file holds only that site's
  name, position and settings (wind direction and tolerance, speed range,
  gust tolerance, unit, rain, daylight, flying window): not whether its
  alerts are on, not whether it is your preferred site, and nothing about
  you or your phone. Whoever receives it sees where the site is. Opening
  such a file with XC Core asks "Add to My Sites?" first; nothing is
  added without your Add, and nothing is sent back to whoever shared it.
- **Sharing a flight**, only when you choose to: through your phone's
  share menu to the app you pick (a flight file: IGC, or KML for Google
  Earth). An IGC file holds the track and, if you entered them under Pilot
  & equipment, your name and your wing. A route badge you share or save
  is a picture with the route's name, the waypoints' names and times and
  the distance, and, unless you switch on "Hide positions and map", the
  waypoints' positions and a drawing of your track (no map from a map
  provider).
- **Reporting a problem with a flight**, only when you choose to
  (Menu → About, or a flight's details in the Flight log): the app
  makes one zip file with the flight's IGC file (see above: the track,
  and your name and wing if you entered them), the app's log from 10
  minutes before takeoff to 10 minutes after landing, your note, the
  app's version, the phone's (or watch's) model and system version and
  the main settings (no names, no routes, no landing point, no device
  addresses). It shows you every file in it first, then opens your
  e-mail app with the zip attached, addressed to XC Core's support
  address. Nothing is sent until you send that
  e-mail yourself; we use the report only to find and fix the problem,
  and delete it when it is no longer needed.
- **Claiming a flight on XContest**, only when you tap Claim on XContest:
  - **Directly from the app** (where your version offers it): the app
    sends to XContest (www.xcontest.org, over HTTPS) the flight's IGC file
    (your track with its positions, times and altitudes, your name and
    wing if you entered them under Pilot & equipment, and your heart rate
    if it was recorded); what you choose on
    the claim screen (public or not, the class, the glider and its
    category, the engine, and XContest's own questions); your XContest
    username and password, over an encrypted connection (HTTPS) and to
    XContest only, as XContest requires. XC Core's own key for
    XContest's service goes with each request, so XContest knows which
    app is asking.
  - **"Remember my XContest login"** (off unless you switch it on) keeps
    your username and password encrypted on the phone with a key in the
    Android Keystore (on iPhone in the Keychain, this device only), never
    in a backup, and sent nowhere but to
    XContest. "Forget my XContest login" (Menu → Settings → Pilot and
    equipment) deletes it. Without it, the login is kept in memory only
    while the app runs.
  - A claim made without a network waits on the phone (the flight's id
    and your choices) and is sent when the phone is online again.
  - Once there, the flight and your login are XContest's, under
    XContest's privacy policy; to change or delete a claimed flight, use
    XContest's website.
  - **Or by sharing the file** through the share menu and claiming it on
    XContest's own website, which the app opens for you; then the app
    itself sends nothing to XContest.
- **Mesh chat**, only while you have it switched on. It works over
  Bluetooth between phones, with no internet and no server; we receive
  nothing.
  - **What your phone sends:** the name you chose (nobody checks it, so it
    needn't be your real one), your position and height about every
    5 seconds, and your voice messages of at most 5 seconds each.
  - **Who gets it:** a **private channel** is encrypted with its name and
    password, so only phones that have both can read and hear it. Anyone
    you give them to, or who sees the QR code or the invite link, can
    join; nobody can be removed, so make a new channel instead. **General**
    (where your version offers it) is open: every XC Core pilot nearby can
    hear you and see your name and position. The app asks you to agree
    before you first use it. Treat General as public.
  - **How far it goes:** about 100 m from phone to phone, but phones with
    Mesh chat on pass messages on: a voice message goes at most 3 such
    steps, a position at most 7, so pilots further away can get them. A phone
    that is not in your private channel can pass a message on but not read
    or play it.
  - **Saved messages:** when you join a private channel you choose whether
    your messages may be saved (the box is empty at first). If you tick
    it, pilots of the channel who record a flight keep what you say with
    it and can use it in videos they export. For 24 hours after a flight,
    phones of the channel that are near each other give one another the
    saved messages of that flight that they missed, over Bluetooth. If
    you don't tick it, XC Core saves your messages on no phone. You can
    change your choice in Menu → Mesh chat at any time; it counts from
    your next message. Messages already saved stay on those phones.
  - Whoever gets a message or a position can record it by other means, and we can't take
    it back. No encryption is perfect: choose a long password that is hard
    to guess.
  - **Report** opens your own e-mail app with the other pilot's name and
    mark, whether it was General or a private channel, and the time. It
    goes to us only if you send it; we use it only to look into the
    report, and delete it when it is no longer needed.
- **Between your phone and your watch**, only if you use XC Core's
  watch app. Everything goes over the phone's own watch connection,
  never to a server of ours:
  - **Apple Watch**, through iOS's watch connection (Bluetooth or Wi-Fi,
    run by iOS under Apple's privacy policy).
  - **Wear OS watch** (the Google Play version), through Google Play
    services' Wear OS connection (Bluetooth or Wi-Fi, run by Google
    Play services under Google's privacy policy). The AppGallery
    version, which doesn't use Google services, can't link a Wear OS
    watch.
  - **Huawei watch** (the AppGallery version, since 1.0.24), through the
    Huawei Health app over Bluetooth, not over the internet. Huawei's
    Wear Engine (in Huawei Health) checks with Huawei's servers that XC
    Core is allowed to reach your watch, and uses your watch's name,
    model, identifiers and status for the connection; Huawei says it
    doesn't store them. Huawei Health and its privacy policy are
    Huawei's.

  **From the phone to the watch:** about once a second while the flight
  screen is open, the flight's numbers (climb, altitude, height, speed,
  flight time, the clock, the flight's state and mode) and, since
  version 1.0.19, the phone's GPS position, altitude and accuracy (so a
  watch recording alongside can fill a gap in its own GPS); warnings;
  the vibration and sound settings; the screen layouts; the setup and
  terrain listed under *What is stored on your watch*; and the commands
  to list, send or delete its flights.

  **From the watch to the phone:** the watch app's version, the watch's
  model and what it can do (barometer, GPS, sound, screen size, free
  storage); the flights it recorded (IGC files, as above); its start,
  end, mode and "Cycle screens" choices; when the phone asks for it in
  low power mode, its barometer readings and GPS positions; while
  recording alongside the phone, its GPS positions, to fill a gap in
  the phone's; and on an Apple Watch its diagnostic log.

  XC Core sends nothing of this to us or to anyone else.

Nothing else: no analytics, no crash reports, no advertising identifiers.

### Your data protection rights

Where a data protection law applies to you (for example the GDPR in the
European Union, or Egypt's Personal Data Protection Law), we process only
what is needed to give you the features you use, and for map, terrain and
update requests
our legitimate interest in showing you a map and keeping the app working.
As we hold no data
about you on any server of ours, there is normally nothing for us to give
you, correct or delete, but you may contact us with any request, and you
may complain to your data protection authority.

### Your choices

- Menu → Settings → Sensors and devices → Permissions lists every permission XC Core uses,
  why, and whether it is allowed, with a button to the phone's settings.
- You can take back the location permission in your phone's settings at
  any time. The flight screen needs it: without it the vario does not
  start.
- To stop XC Core (and its use of your location) with the screen off,
  close it: swipe it away from the recent apps (on iPhone, swipe up and
  hold, then swipe XC Core away). On Android this does not end a flight
  that is being recorded: the recording, and with it the use of your
  location, goes on until you end the flight, in the notification that
  shows it or in the app, so that no flight is lost by accident. A flight
  that the app started by itself at takeoff also ends by itself after the
  landing. After the flight the location can stay on for up to 30 minutes
  for a quick relaunch; its notification has a "Stop GPS" button.
- You can switch the app's notifications off in your phone's settings;
  the app keeps working.
- You can switch off full brightness, Do Not Disturb and the volume in
  flight (Menu → Settings → Screen layout → Display), and take back the Do Not Disturb access in
  your phone's settings.
- You can forget the external vario (Menu → Settings → Sensors and devices →
  Bluetooth vario and GPS) and take back the Bluetooth ("Nearby devices")
  permission in your phone's settings; the phone's own sensors are used.
- Watches (Menu → Settings → Sensors and devices → Watches): you can
  switch off "Send to the watch", change each watch's "Cycle screens"
  choice, and delete the flights kept on the watch; uninstalling the
  watch app removes everything it kept. On an iPhone only the Apple
  Watch is listed; on Android, the Wear OS and Huawei watches. For a
  Huawei watch you can also take back XC Core's permission in the
  Huawei Health app.
- Menu → Settings → Language sets the app's language (and its watch
  app's); choose "Phone language" to follow your phone again.
- On iPhone, Settings → XC Core in the Settings app is where each
  permission (Location, Motion & Fitness, Bluetooth, Photos, Microphone,
  Camera) is changed.
- You can switch off the automatic terrain download (Menu → Settings → Offline areas
  ), and then download terrain yourself for the areas you choose.
- Mesh chat is off until you switch it on (Menu → Mesh chat), and nothing
  of it is sent while it is off. Tap a pilot there to mute, block or
  report them; mute and block work on your phone only. You can take back
  the microphone, camera and Bluetooth permissions in your phone's
  settings.
- In Menu → My Sites you can switch a site's alerts off or delete
  the site; with no sites, nothing is sent to Open-Meteo. The alerts'
  notifications can also be switched off in your phone's settings. On a
  site's tab you can delete its offline map (it is then not downloaded
  again unless you tap Download), choose its radius, and allow or stop
  downloads on mobile data (off by default).
- Menu → Flights and export → Import & export settings writes all your settings
  to a file only when you tap Export, and hands it to the app you choose
  in the share menu; nothing is sent by XC Core itself. The file can hold
  your name and wing, your remembered landing point and route, and your
  external vario's Bluetooth address, so keep it as private as your
  settings.
- Menu → Flights and export → Flights folder (since 1.0.23) switches the
  flights folder and its backup file off or on, and shows where they are.
  Its files stay when XC Core is uninstalled: delete them in your phone's
  Files app if you want them gone.
- You can delete map areas, terrain and logs in the app, or everything
  kept inside the app by uninstalling it (the 3D videos' Mapterhorn
  terrain tiles go only by uninstalling).

### The website xccore.uk

- The website sets no cookies and uses no analytics or advertising. It
  keeps one entry in your browser, on your device only, to remember that
  you closed the language hint.
- As with every website, the companies that deliver it (GitHub Pages and
  Cloudflare) receive your IP address and technical details of the request.
- **Contact form:** your message, and the contact details you enter, go
  through Web3Forms to us. We use them only to answer you.
- **Flight Coach page:** the flight file you open is read in your browser
  and not sent to us. Only when you press "Show real map" does your browser
  load map software and maps from jsDelivr, Mapterhorn, OpenFreeMap and EOX.
  They receive your IP address and which part of the map you look at, which
  shows roughly where the flight was.

### Children

XC Core is a tool for paragliding pilots. It is not directed at children
under 16, and we do not knowingly collect data from them.

### Changes

We will update this policy when the app changes what it does with data,
change the effective date above, and point out important changes in the
app's release notes.

### Contact

Tarek Lasheen, Rehab City, Egypt. Contact: https://xccore.uk/contact/

Messages sent through the contact form are delivered by Web3Forms and used only to reply.

---

## Terms of Service

### 1. Agreement

These terms apply to your use of the XC Core app. By using it you accept
them. XC Core is offered by Tarek Lasheen, Rehab City, Egypt
(https://xccore.uk/contact/).

### 2. Safety: a flight aid, not a certified instrument

**XC Core is a flight aid. It is not a certified flight instrument**, and
it is not approved for navigation, for keeping clear of airspace, terrain,
obstacles or other aircraft, or for any other safety-critical purpose.

- A phone's sensors can be inaccurate, slow or fail without warning, and a
  phone can run out of battery, overheat or close the app.
- The vario, the heights, the thermal picture, the warnings and the voice
  coach's advice are estimates. They can be wrong, late or missing.
- **Mesh chat** is incomplete and delayed: pilots, positions and messages
  can be missing, late or wrong. Never use it to avoid a collision, and
  never rely on it to call for help: it is not an emergency service.
- **You are the pilot in command.** You alone decide whether and how to
  fly, and you are responsible for your flight, your equipment, the
  weather, airspace and the rules that apply to you. Keep your eyes
  outside and never let the app distract you from flying.
- Carry the instruments that the law, your club or your competition
  requires. Use XC Core in addition to them, not instead.
- **Speed mode's height above ground and low-height alert** depend on GPS
  and terrain data, which can be wrong by many metres and do not show trees,
  cables or buildings. "GPS and height above ground are working" means only
  that the app has these data, not that it is safe to fly.
- **You use XC Core at your own risk**, to the extent the law allows.
  Section 8 says what this does not limit.

### 3. Price

The app is free to download. These features are free for a limited time
and will be paid later: XC mode, satellite maps, My Sites, heart rate
from the watch, the 3D replay video and the watch apps. Before we charge
for them, or for any other feature, we will say so in the app and update
these terms; nothing is ever charged without you choosing to buy it, and
the safety features stay free.

### 4. Your licence to use the app

We give you a personal, non-exclusive, non-transferable right to use XC
Core on the devices you own or control, under these terms and the terms of
the store you got it from. XC Core includes open-source software under its
own licences, listed in the app (Menu → About). Apart from
what those licences or the law allow, you may not copy, modify or
redistribute the app.

**Mesh chat:** you are responsible for what you say and for the name you
choose. Don't threaten, insult or harass anyone, don't pretend to be
somebody else, don't share anything unlawful, and don't disturb others in
flight. You can block and report a pilot in the app. As messages go
straight from phone to phone, we don't see them and can't delete them.

### 5. Maps, terrain and other services

Maps and terrain come from third parties (map data © OpenStreetMap
contributors; map style © OpenTopoMap, CC-BY-SA; terrain heights from SRTM
and other sources through the Terrain Tiles dataset on Amazon Web
Services; the Thermals and Skyways overlays © thermal.kk7.ch, CC BY-NC-SA
4.0). My Sites' wind forecasts come from Open-Meteo (weather data by
Open-Meteo.com, CC BY 4.0, from the weather models named in the app). A
forecast is not a guarantee: the day colours and alerts only compare the
forecast with the limits you set; judge the conditions at the site
yourself. We do not control these services and cannot promise that they
are available, complete or correct.

### 6. Updates and changes

We may update the app, change or remove features, and require a newer
version of the app. When a newer version is available to your phone
in its store, the app tells you once and works normally for that
session; from the next start it asks you to update before it can be
used, and your flight log stays open. A version with a safety problem
may be blocked at once. An outdated app is asked to update only on the
ground and with an internet connection, never during a flight, and a
failed check never blocks anything. We may change these terms; the
effective date above shows the latest version.

### 7. No warranty

To the extent the law allows, XC Core is provided "as is", without any
warranty that it is free of errors, accurate, or fit for a particular
purpose.

### 8. Limitation of liability

To the extent the law allows, we are not liable for any indirect or
consequential loss, or for any loss arising from relying on the app in
flight (see section 2). Nothing in
these terms limits liability for death or personal injury caused by
negligence, for fraud, or any other liability that cannot be limited by
law.

### 9. Ending

You can stop using XC Core at any time by uninstalling it. We may stop
offering the app or any of its features.

### 10. Law

These terms are governed by the law of Egypt, without taking away any
protection you have under the mandatory law of the country you live in.

### 11. Contact

Tarek Lasheen, Rehab City, Egypt. Contact: https://xccore.uk/contact/
