"""Write the three pages to docs/. Usage: python build.py NAME"""
import pathlib, shutil, sys

NAME = sys.argv[1]
DATE = "December 25, 2026"
OUT = pathlib.Path("docs")
OUT.mkdir(exist_ok=True)

HOME = """<h1>{N}</h1>
<p>{N} is a personal email app for Windows. It shows mail from several Gmail accounts in one inbox. It was made by one person for their own use and isn't offered to the public.</p>
<h2>What it does with Gmail</h2>
<p>After its user signs in with Google and gives permission, {N} can:</p>
<ul>
<li>download and show recent mail, and search it on the PC</li>
<li>archive, star, move to Trash, or mark messages read or unread when its user chooses to</li>
<li>show the Google profile photo for each connected account</li>
</ul>
<p>The Gmail permission it asks for also covers sending mail. {N} sends a message only when its user chooses to send it.</p>
<h2>Where the mail goes</h2>
<p>{N} runs on its user's PC and talks directly to Google. It has no server of its own, so the developer doesn't receive anyone's mail through it. The <a href="privacy.html">privacy policy</a> has the details.</p>"""

PRIVACY = """<h1>Privacy policy</h1>
<p class="date">Last updated {D}</p>
<p>{N} is a personal Windows email app. It runs on its user's PC and connects directly to Google. It has no server, ads or analytics.</p>
<h2>Google data {N} uses</h2>
<ul>
<li><strong>Gmail messages, attachments and labels, including read and starred status</strong>, to show, search and organize mail, and to notify its user about new mail.</li>
<li><strong>Email address and basic profile</strong>, to identify each connected account and show its photo.</li>
</ul>
<p>{N} changes mail in Gmail when its user archives, stars, trashes or marks a message, or turns on a setting that marks mail as read when opened. The Gmail permission also covers sending. {N} sends a message only when its user chooses to send it.</p>
<h2>Where it is stored</h2>
<p>Everything {N} keeps is on its user's PC:</p>
<ul>
<li>Downloaded messages, their summaries and labels, and drafts of real mail are encrypted with Windows data protection for the signed-in Windows user.</li>
<li>Google sign-in tokens are kept in Windows Credential Manager.</li>
<li>Account addresses, names, profile photos, message times, message IDs and sync details are in a local database that isn't encrypted.</li>
<li>Files its user saves go to the Downloads folder and stay there until deleted.</li>
</ul>
<h2>Sharing</h2>
<p>{N} doesn't sell Google user data, use it for advertising, use it to train AI models, or send it to the developer or to other companies. Mail its user sends goes through Google to the chosen recipients.</p>
<p>Remote images in a message are loaded only if the user allows them. Loading them, or opening a link, contacts the site that hosts it, which may tell the sender that the message was opened.</p>
<p>{N}'s use and transfer of information received from Google APIs follows the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<h2>Deleting data and removing access</h2>
<p>Disconnecting an account in {N}'s settings deletes its sign-in token, account details, drafts and downloaded mail from the PC, and asks Google to end {N}'s access. If Google can't be reached, access can be removed on the <a href="https://myaccount.google.com/connections">Google Account connections page</a>. Disconnecting doesn't delete mail from Gmail.</p>
<h2>Changes and questions</h2>
<p>This page will be updated if the way {N} handles data changes. For questions, use the support address shown on Google's sign-in screen for {N}.</p>"""

TERMS = """<h1>Terms of use</h1>
<p class="date">Last updated {D}</p>
<p>{N} is a personal project made for its developer's own use. It isn't a commercial service and isn't offered to the public.</p>
<ul>
<li>Use {N} only with email accounts you own or have permission to use.</li>
<li>Changes made in {N}, such as moving a message to Trash, also happen in Gmail.</li>
<li>{N} is provided as is, without warranties of any kind. As far as the law allows, the developer isn't responsible for losses that come from using it.</li>
<li>Gmail is provided by Google under Google's own terms. {N} isn't made or endorsed by Google.</li>
<li>You can stop at any time by disconnecting your accounts in {N}'s settings.</li>
</ul>
<p>The <a href="privacy.html">privacy policy</a> explains how {N} handles data. These terms may be updated on this page.</p>"""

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
<footer>{N} is a personal project and isn't affiliated with Google.</footer>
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
