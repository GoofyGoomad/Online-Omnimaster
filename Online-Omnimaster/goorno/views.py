from users.models import *
from goorno.models import *
from base.views import *
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import JsonResponse

# Use direct model values_list when there is time
filler_texts = []
answers = []

# Archive
"""
class W:
    def __init__(self, group, search, url, filler_text, answer):
        self.group = group
        self.search = search
        self.url = url
        self.filler_text = filler_text
        self.answer = answer
    def add(self):
        model_website = WebsitesForGame(
            group = self.group,
            search=self.search,
            url=self.url,
            filler_text = self.filler_text,
            answer = self.answer,
        )
        model_website.save()
"""

@login_required
# View for go or no home page
def goorno_home(request):
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    return render(request, "goorno_home.html")

@login_required
# View for go or no game
def goorno_game(request):
    # Make sure filler texts are empty
    filler_texts.clear()
    answers.clear()
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    
    # Get all values in the SQL column 'group'
    groups = WebsitesForGame.objects.values_list("group", flat=True)
    
    # Do the scramble array function
    groups = do_scramble(groups)
    
    # Current group is the first item in the groups array
    current_group = (list(groups))[0]
    
    # Get content for template
    searches = WebsitesForGame.objects.filter(group=current_group).values_list("search", flat=True)
    current_search = (list(searches))[0]
    
    urls = WebsitesForGame.objects.filter(group=current_group).values_list("url", flat=True)
    urls = do_scramble(urls)
    
    for item in urls:    
        filler_texts.append((list(WebsitesForGame.objects.filter(url=item).values_list("filler_text", flat=True)))[0])
        answers.append(str((list(WebsitesForGame.objects.filter(url=item).values_list("answer", flat=True)))[0]))
    
    filler_text = filler_texts[0]
    print(filler_text)
    
    index["current_group"] = current_group
    index["searches"] = searches
    index["current_search"] = current_search
    index["urls"] = urls
    index["filler_text"] = filler_text
    index["answers"] = answers
    
    return render(
        request, 
        "goorno_game.html",
        index,
    )

# View if the url the user chose was correct
def game_correct(request):
    # Check to see if user came from a url
    try:
        x = Temp.objects.get(username=request.user.username)
    except:
        url = 0
        message = f"Oops, you're not supposed to be here!"
    # If they did come from a url, say the url they chose was correct
    else:
        x = Temp.objects.get(username=request.user.username)
        url = str(x.url)
        message = f"{url} was the correct URL."
        # Remove temp url since user's answer has already been checked
        x.delete()
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    index["message"] = message
    
    return render(request, 'game_correct.html', index)

# View if the url the user chose was wrong
def game_wrong(request):
    # Check to see if user came from a url
    try:
        x = Temp.objects.get(username=request.user.username)
    except:
        url = 0
        message = f"Oops, you're not supposed to be here!"
    # If they did come from a url, say the url they chose was correct
    else:
        x = Temp.objects.get(username=request.user.username)
        url = str(x.url)
        message = f"{url} was the wrong URL."
        # Remove temp url since user's answer has already been checked
        x.delete()
    
    index, bytecoins, username, profile_picture = basic_view(request.user.username)
    index["message"] = message
    
    return render(request, 'game_wrong.html', index)

# Modified version of earn bytecoins for go or no game since this uses multiple urls
def RedirectionChecker(request):
    # Get user data
    username_verification = request.user.username
    bytecoinslist = BytecoinsUserList.objects.get(username=username_verification)
    bytecoins = bytecoinslist.bytecoins
    # Get user's inputs from javascript ajax request
    url = str(request.POST.get('url'))
    answer = str(request.POST.get('answer'))
    
    
    if answer == "True":
        fake_bytecoins = str(bytecoins)
        fake_bytecoins = int(fake_bytecoins)
        fake_bytecoins += 5
        print(fake_bytecoins)
        fake_bytecoins = str(fake_bytecoins)
        bytecoinslist.bytecoins = fake_bytecoins
        bytecoinslist.save()
    
    # Make temp url to remember answer
    x = Temp(username=username_verification, url=url)
    x.save()
    
    return JsonResponse({'answer': answer})

# Yes, this is an archive
"""
current = 0
    
    groups = [
        "Steam",
        "Steam",
        "Steam",
        "Steam",
        "Google Mail",
        "Google Mail",
        "Google Mail",
        "Google Mail",
        "Dropbox",
        "Dropbox",
        "Dropbox",
        "Dropbox",
        "Visual Studio Code",
        "Visual Studio Code",
        "Visual Studio Code",
        "Visual Studio Code",
        "Spotify",
        "Spotify",
        "Spotify",
        "Spotify",
        "Wikipedia",
        "Wikipedia",
        "Wikipedia",
        "Wikipedia",
        "Github",
        "Github",
        "Github",
        "Github",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "ChatGPT",
        "ChatGPT",
        "ChatGPT",
        "ChatGPT",
        "Proton",
        "Proton",
        "Proton",
        "Proton",
        "Discord",
        "Discord",
        "Discord",
        "Discord",
        "Standard Notes",
        "Standard Notes",
        "Standard Notes",
        "Standard Notes",
        "Notesnook",
        "Notesnook",
        "Notesnook",
        "Notesnook",
        "HuggingChat",
        "HuggingChat",
        "HuggingChat",
        "HuggingChat",
        "Immich",
        "Immich",
        "Immich",
        "Immich",
        "Itch.io",
        "Itch.io",
        "Itch.io",
        "Itch.io",
        "SearXNG",
        "SearXNG",
        "SearXNG",
        "SearXNG",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Product Hunt",
        "Product Hunt",
        "Product Hunt",
        "Product Hunt",
        "MusicBee",
        "MusicBee",
        "MusicBee",
        "MusicBee",
        "AliasVault",
        "AliasVault",
        "AliasVault",
        "AliasVault",
        "Figma",
        "Figma",
        "Figma",
        "Figma",
        "Bitwarden",
        "Bitwarden",
        "Bitwarden",
        "Bitwarden",
        "Mullvad VPN",
        "Mullvad VPN",
        "Mullvad VPN",
        "Mullvad VPN",
        "Todoist",
        "Todoist",
        "Todoist",
        "Todoist",
        "Readest",
        "Readest",
        "Readest",
        "Readest",
        "Stack Overflow",
        "Stack Overflow",
        "Stack Overflow",
        "Stack Overflow",
        "Duolingo",
        "Duolingo",
        "Duolingo",
        "Duolingo",
        "Ecosia",
        "Ecosia",
        "Ecosia",
        "Ecosia",
        "SourceForge",
        "SourceForge",
        "SourceForge",
        "SourceForge",
        "freeCodeCamp",
        "freeCodeCamp",
        "freeCodeCamp",
        "freeCodeCamp",
    ]
    searches = [
        "Steam",
        "Steam",
        "Steam",
        "Steam",
        "Google Mail",
        "Google Mail",
        "Google Mail",
        "Google Mail",
        "Dropbox",
        "Dropbox",
        "Dropbox",
        "Dropbox",
        "Visual Studio Code",
        "Visual Studio Code",
        "Visual Studio Code",
        "Visual Studio Code",
        "Spotify",
        "Spotify",
        "Spotify",
        "Spotify",
        "Wikipedia",
        "Wikipedia",
        "Wikipedia",
        "Wikipedia",
        "Github",
        "Github",
        "Github",
        "Github",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "Adobe Photoshop",
        "ChatGPT",
        "ChatGPT",
        "ChatGPT",
        "ChatGPT",
        "Proton",
        "Proton",
        "Proton",
        "Proton",
        "Discord",
        "Discord",
        "Discord",
        "Discord",
        "Standard Notes",
        "Standard Notes",
        "Standard Notes",
        "Standard Notes",
        "Notesnook",
        "Notesnook",
        "Notesnook",
        "Notesnook",
        "HuggingChat",
        "HuggingChat",
        "HuggingChat",
        "HuggingChat",
        "Immich",
        "Immich",
        "Immich",
        "Immich",
        "Itch.io",
        "Itch.io",
        "Itch.io",
        "Itch.io",
        "SearXNG",
        "SearXNG",
        "SearXNG",
        "SearXNG",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Microsoft Onedrive",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Have I Been Pwned",
        "Product Hunt",
        "Product Hunt",
        "Product Hunt",
        "Product Hunt",
        "MusicBee",
        "MusicBee",
        "MusicBee",
        "MusicBee",
        "AliasVault",
        "AliasVault",
        "AliasVault",
        "AliasVault",
        "Figma",
        "Figma",
        "Figma",
        "Figma",
        "Bitwarden",
        "Bitwarden",
        "Bitwarden",
        "Bitwarden",
        "Mullvad VPN",
        "Mullvad VPN",
        "Mullvad VPN",
        "Mullvad VPN",
        "Todoist",
        "Todoist",
        "Todoist",
        "Todoist",
        "Readest",
        "Readest",
        "Readest",
        "Readest",
        "Stack Overflow",
        "Stack Overflow",
        "Stack Overflow",
        "Stack Overflow",
        "Duolingo",
        "Duolingo",
        "Duolingo",
        "Duolingo",
        "Ecosia",
        "Ecosia",
        "Ecosia",
        "Ecosia",
        "SourceForge",
        "SourceForge",
        "SourceForge",
        "SourceForge",
        "freeCodeCamp",
        "freeCodeCamp",
        "freeCodeCamp",
        "freeCodeCamp",
    ]
    urls = [
        "https://store.steampowered.com/",
        "http://store.steampowered.com/",
        "https://store.steampowened.com/",
        "https://store.steampouuered.com/",
        "https://mail.google.com/mail",
        "https://mail.google.com/mai1",
        "https://mail.google.com/maiI",
        "https://mail.gogle.com/mail",
        "https://www.dropbox.com/",
        "https://www.bropbox.com/",
        "https://www.droopbox.com/",
        "http://www.dropbox.com/",
        "https://code.visualstudio.com/",
        "https://code.visorstudio.com/",
        "https://code.visuelstudio.com/",
        "https://code.visualstudIo.com/",
        "https://open.spotify.com/",
        "https://close.spotify.com/",
        "https://open.spotify.conn/",
        "https://open.spotiFy.com/",
        "https://www.wikipedia.org/",
        "https://www.wikipadia.org/",
        "https://www.wihipedia.org/",
        "https://www.wikipedia.orp/",
        "https://github.com/",
        "https://githab.com/",
        "https://githob.com/",
        "https://github.uom/",
        "https://photoshop.adobe.com/",
        "https://photochop.adobe.com/",
        "https://photoshop.abobe.com/",
        "http://photoshop.adobe.com/",
        "https://chatgpt.com/",
        "https://chatgph.com/",
        "https://chatgpt.com/",
        "https://chatgpt.con/",
        "https://proton.me/",
        "https://qroton.me/",
        "http://proton.me/",
        "https://protoh.me/",
        "https://discord.com/",
        "https://dizcord.com/",
        "https://dIscord.com/",
        "http://discord.com/",
        "https://standardnotes.com/",
        "https://standarbnotes.com/",
        "https://standardnote.com/",
        "https://stadardnotes.com/",
        "https://notesnook.com/",
        "https://notestnook.com/",
        "https://notesnoook.com/",
        "https://nutesnook.com/",
        "https://huggingface.co/",
        "https://huggingface.uo/",
        "https://huggingface.ru/",
        "https://huggingfac.co/",
        "https://immich.app/",
        "https://immich.aqp/",
        "https://immich.epp/",
        "https://immch.app/",
        "https://itch.io/",
        "https://itchy.io/",
        "http://itch.io/",
        "https://ittch.io/",
        "https://priv.au/",
        "https://priu.au/",
        "https://privy.au/",
        "https://priv.ru/",
        "https://onedrive.live.com/",
        "https://onedive.live.com/",
        "https://onedrive.lie.com/",
        "https://ondrive.live.com/",
        "https://haveibeenpwned.com/",
        "https://haveibeenpawned.com/",
        "https://haveibeenpwmed.com/",
        "http://haveibeenpwned.com/",
        "https://www.producthunt.com/",
        "https://www.producthant.om/",
        "https://www.producthumt.com/",
        "http://www.producthunt.com/",
        "https://getmusicbee.com/",
        "https://setmusicbee.com/",
        "https://gatmusicbee.com/",
        "https://getmoosicbee.com/",
        "https://www.aliasvault.com/",
        "https://www.aIiasvault.com/",
        "https://www.aliasvaalt.com/",
        "https://www.aliasvauli.com/",
        "https://www.figma.com/",
        "https://www.fijma.com/",
        "https://www.fiigma.com/",
        "https://www.ifigma.com/",
        "https://bitwarden.com/",
        "https://bitvvarden.com/",
        "https://bitwarben.com/",
        "https://bitwardeen.com/",
        "https://mullvad.net/",
        "https://mullwad.net/",
        "https://mullvad.nat/",
        "https://mallvad.net/",
        "https://www.todoist.com/",
        "https://www.todost.com/",
        "https://www.todist.com/",
        "https://www.todoisht.com/",
        "https://readest.com/",
        "https://readezt.com/",
        "https://readesht.com/",
        "http://readest.com/",
        "https://stackoverflow.com/",
        "https://steckoverflow.com/",
        "https://staakoverflow.com/",
        "https://stackoverflovv.com/",
        "https://www.duolingo.com/",
        "https://www.duolingoo.com/",
        "https://www.duolimgo.com/",
        "https://www.buolingo.com/",
        "https://www.ecosia.org/",
        "https://www.acosia.org/",
        "https://www.eccosia.org/",
        "https://www.ecosia.oirg/",
        "https://sourceforge.net/",
        "https://sourceforge.neet/",
        "https://sourceforige.net/",
        "https://isourceforge.net/",
        "https://www.freecodecamp.org/",
        "https://www.freecodcamp.org/",
        "https://www.ifreecodecamp.org/",
        "https://www.feecodecamp.org/",
    ]
    filler_texts = [
        "Steam is the ultimate destination for playing, discussing, and creating games.",
        "Steam is the ultimate destination for playing, discussing, and creating games.",
        "Steam is the ultimate destination for playing, discussing, and creating games.",
        "Steam is the ultimate destination for playing, discussing, and creating games.",
        "Gmail is email that's intuitive, efficient, and useful. 15 GB of storage, less spam, and mobile access.",
        "Gmail is email that's intuitive, efficient, and useful. 15 GB of storage, less spam, and mobile access.",
        "Gmail is email that's intuitive, efficient, and useful. 15 GB of storage, less spam, and mobile access.",
        "Gmail is email that's intuitive, efficient, and useful. 15 GB of storage, less spam, and mobile access.",
        "Discover Dropbox - secure, easy cloud storage for file sharing and collaboration. With Dash, save time and organize all your company content in one place.",
        "Discover Dropbox - secure, easy cloud storage for file sharing and collaboration. With Dash, save time and organize all your company content in one place.",
        "Discover Dropbox - secure, easy cloud storage for file sharing and collaboration. With Dash, save time and organize all your company content in one place.",
        "Discover Dropbox - secure, easy cloud storage for file sharing and collaboration. With Dash, save time and organize all your company content in one place.",
        "Visual Studio Code is a free, open source AI code editor. Build with AI agents that plan, code, and debug for you. Manage multi-agent workflows across environments on Linux, macOS, and Windows.",
        "Visual Studio Code is a free, open source AI code editor. Build with AI agents that plan, code, and debug for you. Manage multi-agent workflows across environments on Linux, macOS, and Windows.",
        "Visual Studio Code is a free, open source AI code editor. Build with AI agents that plan, code, and debug for you. Manage multi-agent workflows across environments on Linux, macOS, and Windows.",
        "Visual Studio Code is a free, open source AI code editor. Build with AI agents that plan, code, and debug for you. Manage multi-agent workflows across environments on Linux, macOS, and Windows.",
        "Spotify is a digital music service that gives you access to millions of songs.",
        "Spotify is a digital music service that gives you access to millions of songs.",
        "Spotify is a digital music service that gives you access to millions of songs.",
        "Spotify is a digital music service that gives you access to millions of songs.",
        "Wikipedia is a free online encyclopedia, created and edited by volunteers around the world and hosted by the Wikimedia Foundation.",
        "Wikipedia is a free online encyclopedia, created and edited by volunteers around the world and hosted by the Wikimedia Foundation.",
        "Wikipedia is a free online encyclopedia, created and edited by volunteers around the world and hosted by the Wikimedia Foundation.",
        "Wikipedia is a free online encyclopedia, created and edited by volunteers around the world and hosted by the Wikimedia Foundation.",
        "GitHub is where people build software. More than 150 million people use GitHub to discover, fork, and contribute to over 420 million projects.",
        "GitHub is where people build software. More than 150 million people use GitHub to discover, fork, and contribute to over 420 million projects.",
        "GitHub is where people build software. More than 150 million people use GitHub to discover, fork, and contribute to over 420 million projects.",
        "GitHub is where people build software. More than 150 million people use GitHub to discover, fork, and contribute to over 420 million projects.",
        "Best-in-class editing and design tools to create, modify, refine, and remix images into content you'll love. Straight from your browser.",
        "Best-in-class editing and design tools to create, modify, refine, and remix images into content you'll love. Straight from your browser.",
        "Best-in-class editing and design tools to create, modify, refine, and remix images into content you'll love. Straight from your browser.",
        "Best-in-class editing and design tools to create, modify, refine, and remix images into content you'll love. Straight from your browser.",
        "Use ChatGPT to answer questions, write, create images, complete work, and code—all in one place. Get started for free or download the app.",
        "Use ChatGPT to answer questions, write, create images, complete work, and code—all in one place. Get started for free or download the app.",
        "Use ChatGPT to answer questions, write, create images, complete work, and code—all in one place. Get started for free or download the app.",
        "Use ChatGPT to answer questions, write, create images, complete work, and code—all in one place. Get started for free or download the app.",
        "Over 100 million people use Proton to stay private and secure online. Get a free Proton account and take back your privacy.",
        "Over 100 million people use Proton to stay private and secure online. Get a free Proton account and take back your privacy.",
        "Over 100 million people use Proton to stay private and secure online. Get a free Proton account and take back your privacy.",
        "Over 100 million people use Proton to stay private and secure online. Get a free Proton account and take back your privacy.",
        "Discord is great for playing games and chilling with friends, or even building a worldwide community. Customize your own space to talk, play, and hang out.",
        "Discord is great for playing games and chilling with friends, or even building a worldwide community. Customize your own space to talk, play, and hang out.",
        "Discord is great for playing games and chilling with friends, or even building a worldwide community. Customize your own space to talk, play, and hang out.",
        "Discord is great for playing games and chilling with friends, or even building a worldwide community. Customize your own space to talk, play, and hang out.",
        "Free your mind. Standard Notes is a free, secure note-taking app with powerful end-to-end encryption, unparalleled privacy features, and seamless cross-platform syncing on unlimited devices.",
        "Free your mind. Standard Notes is a free, secure note-taking app with powerful end-to-end encryption, unparalleled privacy features, and seamless cross-platform syncing on unlimited devices.",
        "Free your mind. Standard Notes is a free, secure note-taking app with powerful end-to-end encryption, unparalleled privacy features, and seamless cross-platform syncing on unlimited devices.",
        "Free your mind. Standard Notes is a free, secure note-taking app with powerful end-to-end encryption, unparalleled privacy features, and seamless cross-platform syncing on unlimited devices.",
        "Express yourself with freedom — no spying, no tracking, only private notes. Unlike Evernote and other note apps, your data is yours alone.",
        "Express yourself with freedom — no spying, no tracking, only private notes. Unlike Evernote and other note apps, your data is yours alone.",
        "Express yourself with freedom — no spying, no tracking, only private notes. Unlike Evernote and other note apps, your data is yours alone.",
        "Express yourself with freedom — no spying, no tracking, only private notes. Unlike Evernote and other note apps, your data is yours alone.",
        "We're on a journey to advance and democratize artificial intelligence through open source and open science.",
        "We're on a journey to advance and democratize artificial intelligence through open source and open science.",
        "We're on a journey to advance and democratize artificial intelligence through open source and open science.",
        "We're on a journey to advance and democratize artificial intelligence through open source and open science.",
        "Self-hosted photo and video management solution. Easily back up, organize, and manage your photos on your own server. Immich helps you browse, search and organize your photos and videos with ease, without sacrificing your privacy.",
        "Self-hosted photo and video management solution. Easily back up, organize, and manage your photos on your own server. Immich helps you browse, search and organize your photos and videos with ease, without sacrificing your privacy.",
        "Self-hosted photo and video management solution. Easily back up, organize, and manage your photos on your own server. Immich helps you browse, search and organize your photos and videos with ease, without sacrificing your privacy.",
        "Self-hosted photo and video management solution. Easily back up, organize, and manage your photos on your own server. Immich helps you browse, search and organize your photos and videos with ease, without sacrificing your privacy.",
        "itch.io is a simple way to find, download and distribute indie games online. Whether you're a developer looking to upload your game or just someone looking for something new to play itch.io has you covered.",
        "itch.io is a simple way to find, download and distribute indie games online. Whether you're a developer looking to upload your game or just someone looking for something new to play itch.io has you covered.",
        "itch.io is a simple way to find, download and distribute indie games online. Whether you're a developer looking to upload your game or just someone looking for something new to play itch.io has you covered.",
        "itch.io is a simple way to find, download and distribute indie games online. Whether you're a developer looking to upload your game or just someone looking for something new to play itch.io has you covered.",
        "SearXNG — a privacy-respecting, open metasearch engine",
        "SearXNG — a privacy-respecting, open metasearch engine",
        "SearXNG — a privacy-respecting, open metasearch engine",
        "SearXNG — a privacy-respecting, open metasearch engine",
        "Download OneDrive on all your devices to access your photos and files from almost anywhere, store them, and share them.",
        "Download OneDrive on all your devices to access your photos and files from almost anywhere, store them, and share them.",
        "Download OneDrive on all your devices to access your photos and files from almost anywhere, store them, and share them.",
        "Download OneDrive on all your devices to access your photos and files from almost anywhere, store them, and share them.",
        "Have I Been Pwned (HIBP) is a data breach search and notification service used by security teams, developers, and MSPs worldwide.",
        "Have I Been Pwned (HIBP) is a data breach search and notification service used by security teams, developers, and MSPs worldwide.",
        "Have I Been Pwned (HIBP) is a data breach search and notification service used by security teams, developers, and MSPs worldwide.",
        "Have I Been Pwned (HIBP) is a data breach search and notification service used by security teams, developers, and MSPs worldwide.",
        "Product Hunt is a curation of the best new products, every day. Discover the latest mobile apps, websites, and technology products that everyone's talking about.",
        "Product Hunt is a curation of the best new products, every day. Discover the latest mobile apps, websites, and technology products that everyone's talking about.",
        "Product Hunt is a curation of the best new products, every day. Discover the latest mobile apps, websites, and technology products that everyone's talking about.",
        "Product Hunt is a curation of the best new products, every day. Discover the latest mobile apps, websites, and technology products that everyone's talking about.",
        "The Ultimate Music Manager and Player. MusicBee makes it easy to organize, find, and play music files on your Windows computer, portable devices and on the web",
        "The Ultimate Music Manager and Player. MusicBee makes it easy to organize, find, and play music files on your Windows computer, portable devices and on the web",
        "The Ultimate Music Manager and Player. MusicBee makes it easy to organize, find, and play music files on your Windows computer, portable devices and on the web",
        "The Ultimate Music Manager and Player. MusicBee makes it easy to organize, find, and play music files on your Windows computer, portable devices and on the web",
        "Open-source, end-to-end encrypted password manager with built-in email aliases. Create a unique identity for every website: in the cloud or self-hosted.",
        "Open-source, end-to-end encrypted password manager with built-in email aliases. Create a unique identity for every website: in the cloud or self-hosted.",
        "Open-source, end-to-end encrypted password manager with built-in email aliases. Create a unique identity for every website: in the cloud or self-hosted.",
        "Open-source, end-to-end encrypted password manager with built-in email aliases. Create a unique identity for every website: in the cloud or self-hosted.",
        "Figma is the canvas where design, code, and AI come together. From first idea to shipped product — go from concept to production with your whole team, in one place.",
        "Figma is the canvas where design, code, and AI come together. From first idea to shipped product — go from concept to production with your whole team, in one place.",
        "Figma is the canvas where design, code, and AI come together. From first idea to shipped product — go from concept to production with your whole team, in one place.",
        "Figma is the canvas where design, code, and AI come together. From first idea to shipped product — go from concept to production with your whole team, in one place.",
        "Bitwarden is the most trusted password manager for passwords and passkeys at home or at work, on any browser or device.",
        "Bitwarden is the most trusted password manager for passwords and passkeys at home or at work, on any browser or device.",
        "Bitwarden is the most trusted password manager for passwords and passkeys at home or at work, on any browser or device.",
        "Bitwarden is the most trusted password manager for passwords and passkeys at home or at work, on any browser or device.",
        "Free the internet from mass surveillance and censorship. Fight for privacy with Mullvad VPN and Mullvad Browser.",
        "Free the internet from mass surveillance and censorship. Fight for privacy with Mullvad VPN and Mullvad Browser.",
        "Free the internet from mass surveillance and censorship. Fight for privacy with Mullvad VPN and Mullvad Browser.",
        "Free the internet from mass surveillance and censorship. Fight for privacy with Mullvad VPN and Mullvad Browser.",
        "Trusted by 30 million people and teams. Todoist is the world's favorite task manager and to-do list app. Finally become focused, organized and calm.",
        "Trusted by 30 million people and teams. Todoist is the world's favorite task manager and to-do list app. Finally become focused, organized and calm.",
        "Trusted by 30 million people and teams. Todoist is the world's favorite task manager and to-do list app. Finally become focused, organized and calm.",
        "Trusted by 30 million people and teams. Todoist is the world's favorite task manager and to-do list app. Finally become focused, organized and calm.",
        "Readest is a free, open-source ebook reader for EPUB and PDF. Read across macOS, Windows, Linux, Android, iOS, and Web with highlights, notes, split-screen reading, TTS, and cloud sync.",
        "Readest is a free, open-source ebook reader for EPUB and PDF. Read across macOS, Windows, Linux, Android, iOS, and Web with highlights, notes, split-screen reading, TTS, and cloud sync.",
        "Readest is a free, open-source ebook reader for EPUB and PDF. Read across macOS, Windows, Linux, Android, iOS, and Web with highlights, notes, split-screen reading, TTS, and cloud sync.",
        "Readest is a free, open-source ebook reader for EPUB and PDF. Read across macOS, Windows, Linux, Android, iOS, and Web with highlights, notes, split-screen reading, TTS, and cloud sync.",
        "Stack Overflow | The World's Largest Online Community for Developers",
        "Stack Overflow | The World's Largest Online Community for Developers",
        "Stack Overflow | The World's Largest Online Community for Developers",
        "Stack Overflow | The World's Largest Online Community for Developers",
        f"Learn languages by playing a game. It's 100% free, fun, and scientifically proven to work.",
        f"Learn languages by playing a game. It's 100% free, fun, and scientifically proven to work.",
        f"Learn languages by playing a game. It's 100% free, fun, and scientifically proven to work.",
        f"Learn languages by playing a game. It's 100% free, fun, and scientifically proven to work.",
        f"Ecosia uses 100% of its profits for the planet and produces enough renewable energy to power all searches twice over.",
        f"Ecosia uses 100% of its profits for the planet and produces enough renewable energy to power all searches twice over.",
        f"Ecosia uses 100% of its profits for the planet and produces enough renewable energy to power all searches twice over.",
        f"Ecosia uses 100% of its profits for the planet and produces enough renewable energy to power all searches twice over.",
        "Compare the best free open source software at SourceForge. Free, secure and fast open source software downloads from the largest open source applications and software directory.",
        "Compare the best free open source software at SourceForge. Free, secure and fast open source software downloads from the largest open source applications and software directory.",
        "Compare the best free open source software at SourceForge. Free, secure and fast open source software downloads from the largest open source applications and software directory.",
        "Compare the best free open source software at SourceForge. Free, secure and fast open source software downloads from the largest open source applications and software directory.",
        "Learn to Code — For Free freeCodeCamp is a donor-supported tax-exempt 501 (c) (3) charitable organization (United States Federal Tax Identification Number: 82-0779546).",
        "Learn to Code — For Free freeCodeCamp is a donor-supported tax-exempt 501 (c) (3) charitable organization (United States Federal Tax Identification Number: 82-0779546).",
        "Learn to Code — For Free freeCodeCamp is a donor-supported tax-exempt 501 (c) (3) charitable organization (United States Federal Tax Identification Number: 82-0779546).",
        "Learn to Code — For Free freeCodeCamp is a donor-supported tax-exempt 501 (c) (3) charitable organization (United States Federal Tax Identification Number: 82-0779546).",
    ]
    answers = [
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
    ]
    
    for group in groups:
        search = searches[current]
        url = urls[current]
        filler_text = filler_texts[current]
        answer = answers[current]
        
        x = W(group, search, url, filler_text, answer)
        x.add()
        
        current += 1
"""
