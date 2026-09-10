> [!WARNING]
> Online Omnimaster is an experimental web application made by a solo developer, so prepare to encounter bugs.

# Online-Omnimaster

A creative and innovative web application designed as a game to encourage online safety for young Australians.

### Contents
[Important Notes](#Important-Notes)

[Install](#Install)

[Development (Or if install not working)](#Development-(Or-if-install-not-working))

## Important Notes
The webpages were mainly tested on a 100% scale screen with a 1920x1080 resolution.

The project is made a beginner dev that used Django for the first time, so prepare to encounter some instability.

It was mainly coded in Fedora Linux, so compatibility with other operating systems may be non-existent.

## Install

Tools needed to install the web app were:

[Docker](https://www.docker.com/)

[Docker Compose](https://docs.docker.com/compose/install/)

[Git](https://git-scm.com/)


Docker was solely used for a production ready environment. This is because it is universal for most systems and easy to set up.

To start, first go to the terminal and download this git repo with:
```
git clone https://codeberg.org/GoofyGoomad/Online-Omnimaster
```
Then go into the folder with:
```
cd Online-Omnimaster/Online-Omnimaster
```
Rename the ```example.env``` to ```.env```.

Configure the ```.env``` values with your preferred options.

The default values are:
```
DEBUG=False
SECRET_KEY=insert-secret-key-here
TIME_ZONE=Australia/Brisbane
OLLAMA_BASE_URL=http://0.0.0.0:11434/
OLLAMA_DEFAULT_MODEL=llama3.2
OLLAMA_TIMEOUT=120
```
Keep ```DEBUG=False``` since you are running it in production.

Change the ```SECRET_KEY``` if you want to have a different and more private key.

Set ```TIME_ZONE``` to your preferred ```Country/City```.

Keep the ```OLLAMA``` values to the defaults unless you know what you are doing.

Finally, if you have all the required tools, just run:
```
docker compose up -d
```
You also need to activate the Ollama AI with:
```
docker exec -it ollama ollama run llama3
```
After that, you are all setup and the url for the webapp should be at:
```
http://localhost:8000/
```

## Development (Or if install not working)

To get the source code, use git to clone the repository:
```
git clone https://codeberg.org/GoofyGoomad/Online-Omnimaster
```
Go to where the requirements are and install them:
```
cd Online-Omnimaster/Online-Omnimaster
pip install -r requirements.txt
```
To run the server just enter:
```
python manage.py runserver
```

Now you are all set to develop it!