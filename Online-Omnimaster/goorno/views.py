from django.shortcuts import render
from goorno.models import *

class W:
    def __init__(self, group, search, url, filler_text, answer, explanation):
        self.group = group
        self.search = search
        self.url = url
        self.filler_text = filler_text
        self.answer = answer
        self.explanation = explanation
    def add(self):
        model_website = WebsitesForGame(
            group = self.group,
            search=self.search,
            url=self.url,
            filler_text = self.filler_text,
            answer = self.answer,
            explanation = self.explanation,
        )
        model_website.save()

def goorno_home(request):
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
        "https://store.steampowered.com/"
        "http://store.steampowered.com/"
        "https://store.steampowened.com/"
        "https://store.steampouuered.com/"
        "https://mail.google.com/mail"
        "https://mail.google.com/mail"
        "https://mail.google.com/mail"
        "https://mail.google.com/mail"
        "https://www.dropbox.com/"
        "https://www.dropbox.com/"
        "https://www.dropbox.com/"
        "https://www.dropbox.com/"
        "https://code.visualstudio.com/"
        "https://code.visualstudio.com/"
        "https://code.visualstudio.com/"
        "https://code.visualstudio.com/"
        "https://open.spotify.com/"
        "https://open.spotify.com/"
        "https://open.spotify.com/"
        "https://open.spotify.com/"
        "https://www.wikipedia.org/"
        "https://www.wikipedia.org/"
        "https://www.wikipedia.org/"
        "https://www.wikipedia.org/"
        "https://github.com/"
        "https://github.com/"
        "https://github.com/"
        "https://github.com/"
        "https://photoshop.adobe.com/"
        "https://photoshop.adobe.com/"
        "https://photoshop.adobe.com/"
        "https://photoshop.adobe.com/"
        "https://chatgpt.com/"
        "https://chatgpt.com/"
        "https://chatgpt.com/"
        "https://chatgpt.com/"
        "https://proton.me/"
        "https://proton.me/"
        "https://proton.me/"
        "https://proton.me/"
        "https://discord.com/"
        "https://discord.com/"
        "https://discord.com/"
        "https://discord.com/"
        "https://standardnotes.com/"
        "https://standardnotes.com/"
        "https://standardnotes.com/"
        "https://standardnotes.com/"
        "https://notesnook.com/"
        "https://notesnook.com/"
        "https://notesnook.com/"
        "https://notesnook.com/"
        "https://huggingface.co/"
        "https://huggingface.co/"
        "https://huggingface.co/"
        "https://huggingface.co/"
        "https://immich.app/"
        "https://immich.app/"
        "https://immich.app/"
        "https://immich.app/"
        "https://itch.io/"
        "https://itch.io/"
        "https://itch.io/"
        "https://itch.io/"
        "https://priv.au/"
        "https://priv.au/"
        "https://priv.au/"
        "https://priv.au/"
        "https://onedrive.live.com/"
        "https://onedrive.live.com/"
        "https://onedrive.live.com/"
        "https://onedrive.live.com/"
        "https://haveibeenpwned.com/"
        "https://haveibeenpwned.com/"
        "https://haveibeenpwned.com/"
        "https://haveibeenpwned.com/"
        "https://www.producthunt.com/"
        "https://www.producthunt.com/"
        "https://www.producthunt.com/"
        "https://www.producthunt.com/"
        "https://getmusicbee.com/"
        "https://getmusicbee.com/"
        "https://getmusicbee.com/"
        "https://getmusicbee.com/"
    ]
    filler_text = [
        
    ]
    answer = []
    explanation = []
    
    return render(request, "goorno_home.html")