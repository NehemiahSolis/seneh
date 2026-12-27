"""Write the three pages to docs/. Usage: python build.py NAME"""
import pathlib, shutil, sys

NAME = sys.argv[1]
DATE = "December 26, 2026"
OUT = pathlib.Path("docs")
OUT.mkdir(exist_ok=True)

HOME = """<h1>{N}</h1>
<p>{N} is a personal email app for Windows. It shows mail from several Gmail accounts in one inbox. It was made by one person for their own use and isn't offered to the public.</p>
<h2>What it does with Gmail</h2>
<p>After its user signs in with Google and gives permission, {N} can:</p>
<ul>
<li>download, show and search recent mail on the PC</li>
<li>archive, star, move to Trash, or mark messages read or unread when its user chooses to</li>
<li>send, reply to and forward messages when its user presses Send</li>
<li>show the Google profile photo for each connected account</li>
</ul>
<h2>How it protects mail</h2>
<ul>
<li><strong>No server.</strong> {N} talks directly to Google from its user's PC. The developer receives nothing through it.</li>
<li><strong>No passwords.</strong> Sign-in happens on Google's own page in the browser. {N} never sees the password.</li>
<li><strong>Encrypted on the PC.</strong> Mail, drafts and settings are encrypted for the signed-in Windows user.</li>
<li><strong>No tracking.</strong> {N} has no ads or analytics. It blocks images from outside a message until its user allows them.</li>
</ul>
<p>The <a href="privacy.html">privacy policy</a> has the details, including what {N} can't protect against.</p>"""

PRIVACY = """<h1>Privacy policy</h1>
<p class="date">Last updated {D}. Describes {N} 0.8 and later.</p>
<p>{N} is a personal Windows email app. It keeps mail on its user's PC and connects directly to Google. It has no server, ads or analytics, and its developer can't see anyone's mail through it.</p>

<h2>Google data {N} uses</h2>
<table>
<tr><th>Data</th><th>Why</th></tr>
<tr><td>Messages, attachments and labels</td><td>To show, search and organize mail, and to announce new mail</td></tr>
<tr><td>Permission to change mail</td><td>To archive, star, trash or mark messages when the user does so in {N}, or turns on marking mail as read when opened</td></tr>
<tr><td>Permission to send mail</td><td>To send a message after the user presses Send</td></tr>
<tr><td>To, Cc and Bcc lines of mail sent in the past year (0.9.2 and later)</td><td>To recognize mail from people the user has written to</td></tr>
<tr><td>Email address, sender name and profile photo</td><td>To identify each account and put the right name on sent mail</td></tr>
</table>
<p>Google combines reading, changing and sending mail in one permission. {N} never deletes mail permanently from Gmail. It uses this data only for the features above.</p>

<h2>What is stored, and where</h2>
<p>Everything {N} keeps is on its user's PC:</p>
<ul>
<li><strong>Encrypted with Windows data protection:</strong> downloaded messages and attachments, labels, drafts, settings, profile photos and, from 0.9.2, the addresses the user has written to with the date of the latest message to each. Only the same Windows account can unlock them.</li>
<li><strong>In Windows Credential Manager:</strong> the Google sign-in token for each account.</li>
<li><strong>Not encrypted:</strong> account addresses and the names and colors given to them, message times and IDs, snooze times and sync details. They are in {N}'s data folder, which is limited to the user's Windows account, Windows itself and the PC's administrators.</li>
<li><strong>In the Downloads folder:</strong> attachments the user saves. These are ordinary files.</li>
</ul>

<h2>How long it is kept</h2>
<p>{N} keeps about the last 30 days of mail, plus starred, snoozed and set-aside messages. Older mail is removed from the PC as {N} syncs, and stays in Gmail. Drafts stay until they are sent or discarded. Addresses the user has written to stop being used a year after the latest message to them, and are deleted at the next daily check.</p>

<h2>What leaves the PC</h2>
<ul>
<li><strong>Google</strong> receives the requests needed to sign in, sync, change and send mail. All of them use encrypted connections.</li>
<li><strong>Recipients</strong> receive the messages the user sends.</li>
<li><strong>Image hosts</strong> are contacted only if the user allows images for a message or a sender. They can then see the PC's internet address and that the message was opened. {N} doesn't load images too small to see, which are often used for tracking, and doesn't keep image cookies after it closes.</li>
<li><strong>Websites</strong> are contacted when the user opens a link, after {N} shows where it leads. They open in the user's browser.</li>
<li><strong>Microsoft</strong> provides Windows and the web component that {N} uses to draw its window. They may send Microsoft diagnostic data, or check downloaded files for safety, according to the PC's Windows settings.</li>
</ul>
<p>{N} doesn't sell Google user data, use it for advertising, use it to train AI models, or give it to anyone else. No person reads it except the user.</p>
<p>{N}'s use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>

<h2>Other protections</h2>
<ul>
<li>Messages open in a frame that can't run scripts.</li>
<li>{N} warns when Gmail reports that a sender's address failed its check, and when a link's text names a different site.</li>
<li>Saved attachments are marked as coming from the internet, so Windows can check them.</li>
</ul>

<h2>What {N} can't protect against</h2>
<p>No app can promise complete security. {N}'s encryption doesn't stop malware running on the PC, or someone using the PC while it is unlocked. Notifications can show a sender and subject on the screen, and can be turned off in settings. A screen lock, Windows updates, device encryption and Google's 2-Step Verification all help.</p>

<h2>Deleting data and removing access</h2>
<p>Disconnecting an account in {N}'s settings deletes its sign-in token, account details, drafts, downloaded mail and the addresses the user has written to from the PC, and asks Google to end {N}'s access. If Google can't be reached, access can be removed on the <a href="https://myaccount.google.com/connections">Google Account connections page</a>. Mail in Gmail and files in Downloads aren't affected.</p>
<p>Disconnect every account before uninstalling {N}, because uninstalling doesn't end its access to Google.</p>

<h2>Changes and questions</h2>
<p>This page will be updated before {N} uses Google data in a new way, and <a href="https://github.com/NehemiahSolis/seneh/commits/main/docs/privacy.html">earlier versions stay public</a>. For questions or to report a security problem, use the support address shown on Google's sign-in screen for {N}. Please don't include private mail in a report.</p>"""

TERMS = """<h1>Terms of use</h1>
<p class="date">Last updated {D}</p>
<p>{N} is a personal project made for its developer's own use. It is free, isn't a commercial service, and isn't offered to the public. By using {N}, you agree to these terms.</p>
<h2>Using {N}</h2>
<ul>
<li>Use {N} only with email accounts you own or have permission to use.</li>
<li>Don't use it to send spam, malware, or anything unlawful, or to get around Gmail's limits.</li>
<li>You are responsible for the messages you send, and for keeping your PC and Google Account secure.</li>
</ul>
<h2>Your mail</h2>
<ul>
<li>Your mail stays yours. {N} claims no rights to it. The <a href="privacy.html">privacy policy</a> explains how it is handled.</li>
<li>Changes made in {N}, such as moving a message to Trash, also happen in Gmail. Gmail empties its Trash after 30 days.</li>
<li>A sent message can't be recalled after the short undo time.</li>
<li>{N} isn't a backup. It keeps only recent mail.</li>
</ul>
<h2>Security warnings</h2>
<p>{N}'s warnings about senders and links are there to help, but they can miss dangerous mail or flag safe mail. Use your own judgment before you open a file, follow a link, or share information.</p>
<h2>No warranty</h2>
<p>{N} is provided as is, without warranties of any kind. It may have faults, stop working, or change. As far as the law allows, the developer isn't responsible for losses that come from using it. Nothing here limits rights that the law doesn't allow to be limited.</p>
<h2>Google and Microsoft</h2>
<p>Gmail is provided by Google, and Windows by Microsoft, under their own terms. {N} isn't made or endorsed by either.</p>
<h2>Stopping and changes</h2>
<p>You can stop at any time by disconnecting your accounts in {N}'s settings and uninstalling it. These terms may be updated on this page. The date above shows the latest change.</p>"""

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><a class="name" href="./">{N}</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of use</a></header>
<main>
{B}
</main>
<footer>{N} is a personal project and isn't affiliated with Google or Microsoft.</footer>
</body>
</html>
"""

def fill(s, **kw):
    for k, v in {**kw, "D": DATE, "N": NAME}.items():
        s = s.replace("{" + k + "}", v)
    return s

for file, title, body in [
    ("index.html", "{N}, a personal email app", HOME),
    ("privacy.html", "Privacy policy for {N}", PRIVACY),
    ("terms.html", "Terms of use for {N}", TERMS),
]:
    (OUT / file).write_text(fill(PAGE, T=title, B=body), encoding="utf-8", newline="\n")
shutil.copy("style.css", OUT / "style.css")
(OUT / ".nojekyll").touch()
