"""English text (default). Names of app screens and buttons match the app's English strings."""

APP_NAME = "Soba Keyboard"
NAV = {"features": "Features", "faq": "FAQ", "privacy": "Privacy"}

HOME_TITLE = "Soba Keyboard · No ads. No servers."
HOME_DESCRIPTION = "An Android keyboard for English, Korean and Japanese. Custom themes, fonts and offline translation, and nothing you type leaves your phone."
HERO_TITLE = "No ads. No servers."
HERO_BODY = "A clean, customizable keyboard that adapts to your typing and keeps everything you write on your phone."
PILLS = ["Android", "English · 한국어 · 日本語"]
PLAY = "Get it on Google Play"
SHOT_ALTS = [
    "No ads. No servers. What you type stays on your phone",
    "Fewer typos, faster replies: Helko becomes Hello",
    "Just slide to type: glide across the letters",
    "Write in English, send in Korean: See you tomorrow becomes 내일 보자",
    "Make every key feel like yours: themes and your own fonts",
]

FEATURES_TITLE = "What it does"
FEATURES = [
    ("Make it yours", [
        "Light, dark and pastel themes, or create your own with custom colors and photo backgrounds",
        "Choose your own key font and adjust the keyboard's size and position",
        "One-handed mode, a floating keyboard, and a split layout in landscape",
        "A toolbar you arrange yourself: emoji search, emoticons, clipboard history, text editing, translation, voice input",
    ]),
    ("Type faster, fix less", [
        "Next-word suggestions and autocorrect for English and Korean",
        "Learns your touch: adapts to where you actually press each key, so fewer keys are missed",
        "Glide typing: slide across the keys without lifting your finger (English and Korean)",
        "Japanese kana-kanji conversion with predictive candidates",
    ]),
    ("Translate as you type", [
        "Write in your language and send in another, without leaving your chat",
        "Translation runs on your device after a one-time language download",
    ]),
    ("Languages and layouts", [
        "English: QWERTY, QWERTZ, AZERTY, Dvorak, Colemak",
        "Korean: Dubeolsik, Cheonjiin, Danmoeum, Naratgeul and Vega. Cheonjiin, Naratgeul and Vega are 12-key Korean layouts, each also available as a centered layout with flick input",
        "Japanese: 12-key flick, Romaji QWERTY",
        "Switch languages with one key or by sliding on the space bar",
    ]),
]

PRIVACY_TITLE = "Private by design"
PRIVACY_POINTS = [
    "The developer runs no servers and never receives what you type",
    "Learned words, text shortcuts and clipboard history are stored only on your device, encrypted",
    "Learning stops automatically in password fields, incognito fields and on the lock screen",
    "Voice input uses on-device speech recognition",
]
PRIVACY_LINK = "Read the privacy policy"

HELP_TITLE = "Help and feedback"
HELP_FAQ_TITLE = "FAQ"
HELP_FAQ_BODY = "Turning the keyboard on, changing languages and layouts, translation, deleting learned data"
HELP_FAQ_LINK = "Read the FAQ"
HELP_CONTACT_TITLE = "Send feedback"
HELP_CONTACT_BODY = "Tap Send feedback at the bottom of the app's home screen. It writes an email with a diagnostic file attached, which helps us find the problem."

FAQ_TITLE = "Frequently asked questions"
FAQ_DESCRIPTION = "Turning on Soba Keyboard, languages and layouts, translation, voice input, learned data and how to contact us"
FAQ = [
    ("How do I turn the keyboard on?", """
<p>Open the Soba Keyboard app and follow the two steps:</p>
<ol>
<li><strong>Turn on the keyboard</strong>: turn on Soba Keyboard in system settings, then come back.</li>
<li><strong>Set as default keyboard</strong>: choose Soba Keyboard from the list.</li>
</ol>
<p>The warning shown when you turn it on (saying the keyboard may collect what you type) is the same message Android shows for every keyboard. Soba Keyboard never sends what you type to the developer.</p>
"""),
    ("How do I add and switch languages?", """
<p>In the app, go to <strong>Languages &amp; layouts → Add a language</strong> to turn on English, Korean or Japanese.</p>
<p>While typing, tap the globe-shaped language key or slide the space bar left or right. Touch and hold the language key to pick one of your languages directly.</p>
"""),
    ("Where do I change the layout, such as QWERTY or Cheonjiin?", """
<p>In the app, open <strong>Languages &amp; layouts</strong>, tap a language, and choose under <strong>Keyboard layout</strong>.</p>
<p>To use a different layout in portrait and landscape, set it on the same screen.</p>
"""),
    ("How do I translate? Does it need the internet?", """
<p>Tap the translate button on the toolbar above the keys. The first time you use a language, it is downloaded once, which needs the internet. After that, translation runs on your device.</p>
<p>If you don't see the translate button, it is under More (•••) on the toolbar. Tap <strong>Edit</strong> there to move the tools you use most onto the toolbar.</p>
"""),
    ("How is voice input handled?", """
<p>Tap the microphone button on the toolbar (or under More •••). If your device has a speech recognition language pack for that language, speech is turned into text on your device and never leaves it. You can install language packs in the app under <strong>Voice typing</strong>.</p>
<p>On devices that can't use language packs, the keyboard hands off to another voice input app you installed, and that app's policy applies.</p>
"""),
    ("Why don't my words show up in password fields?", """
<p>In password fields, fields that ask keyboards not to learn (such as incognito mode), and on the lock screen, the keyboard does not learn words and does not show your learned words, text shortcuts or clipboard history, to protect your data.</p>
"""),
    ("The keyboard appears without my theme, or with default settings", """
<p>If the keyboard stops repeatedly, it first starts without your theme, font and effects so you can keep typing. If it still stops, it starts with default settings.</p>
<p>When the keyboard restarts, it tries your settings again once and returns to them if nothing goes wrong. If it doesn't, a notice appears on the app's home screen where you can reset. Learned words, text shortcuts, your dictionary and your themes are kept.</p>
<p>Please let us know with <strong>Send feedback</strong> so we can fix it.</p>
"""),
    ("How do I delete learned words or touch habits?", """
<p>In the app, open <strong>Dictionary &amp; learning</strong> and tap <strong>Delete word learning history</strong> or <strong>Delete touch habit history</strong>.</p>
<p>Text shortcuts and the personal dictionary can be deleted on their own screens, and clipboard history on the keyboard's clipboard screen.</p>
"""),
    ("Does anything I type leave my phone?", """
<p>No. The developer runs no servers and never receives what you type. Learned words, text shortcuts and clipboard history are stored only on your device, encrypted.</p>
<p>Features that use Google services, such as downloading translation languages, are described in the <a href="/privacy/">privacy policy</a>.</p>
"""),
    ("How do I report a problem?", """
<p>Tap <strong>Send feedback</strong> at the bottom of the app's home screen. Your email app opens a message to the developer with a diagnostic file attached that helps us find the problem. Please describe what happened and send it.</p>
<p>The diagnostic file contains nothing you typed and no personal data. See the <a href="/privacy/#contact-us">privacy policy</a> for what it includes.</p>
"""),
]
FAQ_CONTACT_TITLE = "Didn't find your answer?"
FAQ_CONTACT_BODY = "Tap Send feedback on the app's home screen, or email {email}."

POLICY_TITLE = "Soba Keyboard Privacy Policy"
POLICY_DESCRIPTION = "How Soba Keyboard handles information."
POLICY = """<h1>Soba Keyboard Privacy Policy</h1>
<p class="meta">Effective date: December 26, 2026</p>

<p>This policy explains how the Android app <strong>Soba Keyboard</strong> (package <code>com.sobakeyboard</code>) handles information.</p>

<h2>Summary</h2>
<ul>
  <li>The developer runs no servers and never receives what you type with the keyboard.</li>
  <li>Personal data such as learned words, text shortcuts, and clipboard history stays on your device.</li>
  <li>Translation, key fonts, and crash statistics use Google services, and GIFs use KLIPY, described below.</li>
  <li>The developer receives an email and diagnostic information only when you send them with <em>Send feedback</em>.</li>
</ul>

<h2>Information stored only on your device</h2>
<p>The following is stored on your device to help you type and is never sent to the developer or anyone else. It is kept in encrypted storage that opens only after you unlock the device, and it is excluded from Android backup and device-to-device transfer.</p>
<ul>
  <li>Learned words, word suggestion history, and words you hid from suggestions</li>
  <li>Email addresses you typed (for completion in email fields)</li>
  <li>Text shortcuts and your user dictionary</li>
  <li>Clipboard history</li>
  <li>Learned touch positions (where you press keys, used to reduce typos)</li>
  <li>Japanese conversion learning history</li>
</ul>
<p>In password fields, fields that ask keyboards not to learn (such as incognito mode), and on the lock screen, the keyboard does not learn words or show personal data.</p>

<h2>Settings and your themes</h2>
<p>Keyboard settings, themes you create, and photos you choose as theme backgrounds are stored on your device. If you turned on Android backup, they may be included in your own Google account backup. The developer cannot access that backup.</p>

<h2>Permissions</h2>
<ul>
  <li><strong>Microphone:</strong> used only when you tap the voice typing button. Speech is converted to text by on-device speech recognition; recordings are not saved or sent to the developer. If on-device recognition is unavailable, the keyboard may hand off to another voice input method you installed, whose own policy then applies.</li>
  <li><strong>Vibration:</strong> used for key press feedback.</li>
  <li><strong>Internet:</strong> used by the Google services and KLIPY below.</li>
</ul>

<h2>Google services</h2>
<ul>
  <li><strong>Translation (ML Kit):</strong> the first time you translate into or from a language, its translation model is downloaded from Google; translation itself runs on your device. For diagnostics and usage analytics, ML Kit sends Google information such as device and app information, device or installation identifiers, performance metrics, and the translation languages you configured. See the <a href="https://developers.google.com/ml-kit/android-data-disclosure">ML Kit data disclosure</a>.</li>
  <li><strong>Key fonts:</strong> some key fonts are downloaded through the Google Play services font provider, which receives the requested font name.</li>
  <li><strong>Crash statistics:</strong> if the app crashes and you allowed your device to share diagnostics, Google Play collects crash statistics and shows them to the developer in aggregate.</li>
</ul>
<p>This information is processed under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. The developer does not sell or share it.</p>

<h2 id="gif">GIFs (KLIPY)</h2>
<p>GIFs are provided by KLIPY (Kikliko, Inc., United States). After you tap <em>Continue</em> in the notice shown when you first open the GIF screen, your device sends KLIPY your search terms or chosen category, the GIFs you view, the IDs of GIFs you send or recently sent, your IP address, and the app's display language and region while you use the screen. The developer does not receive this information. Nothing else you type is sent. The IDs of recently sent GIFs are stored on your device.</p>
<p>This information is processed under the <a href="https://klipy.com/support/privacy-policy">KLIPY Privacy Policy</a>. KLIPY states that it may use information such as search terms, content viewed, and approximate location derived from IP address for advertising. Soba Keyboard does not show KLIPY ads and is developed independently of KLIPY.</p>

<h2 id="contact-us">Send feedback</h2>
<p>When you tap <em>Help &amp; feedback → Send feedback</em> on the settings app's home screen, your email app opens a message addressed to the developer with a diagnostic file attached. Nothing is sent until you tap send yourself, and you can remove the attachment before sending. The diagnostic file contains:</p>
<ul>
  <li>App version, device model, Android version, and system languages</li>
  <li>Display information: size and density, font size, posture (such as folded or unfolded), navigation mode, and whether dark mode is on</li>
  <li>Whether Soba Keyboard is the selected keyboard (if not, the package name of the selected keyboard app)</li>
  <li>A summary of keyboard settings: the languages and layouts you use, the keyboard mode, whether you changed the theme, font or effects, the theme's light or dark setting, and whether the theme has a photo</li>
  <li>Records of how the app exited (time, reason, memory use) and summaries of crashes and times it stopped responding (error type and code location)</li>
  <li>Records of the keyboard starting in safe mode after stopping repeatedly (time, level, number of stops)</li>
  <li>Keyboard engine errors (type, count, code location)</li>
  <li>Records of pressing the Send, Search or Go key in an empty text field (time, key, whether the app you were using responded)</li>
</ul>
<p>It does not contain anything you typed, learned words, text shortcuts, clipboard history, or theme names and photos. The email reaches the developer's Gmail account together with what you wrote and your email address. We use it only to solve the problem and delete it once the problem is solved.</p>

<h2>Retention and deletion</h2>
<ul>
  <li>Information on your device stays there until you delete it or uninstall the app; uninstalling removes all of it.</li>
  <li>In the settings app, under <em>Dictionary &amp; learning</em>, <em>Delete learned words and data</em> and <em>Delete learned touch positions</em> erase learned data; text shortcuts, the Japanese user dictionary, and clipboard history can be deleted from their own screens.</li>
  <li>The developer keeps none of your information other than feedback emails. To have an email you sent deleted sooner, contact us below.</li>
</ul>

<h2>Children</h2>
<p>The app can be used by people of any age and does not collect information about children. However, KLIPY does not offer its services to children under 13 (or under 16 for residents of the European Union, United Kingdom, Liechtenstein, Norway, or Iceland), and people under 18 may use them only with a parent or guardian.</p>

<h2>Changes</h2>
<p>Changes are posted on this page with a new effective date. The change history is public in the <a href="{history}">repository</a>.</p>

<h2>Contact</h2>
<p>Soba Keyboard developer · {email}</p>"""
