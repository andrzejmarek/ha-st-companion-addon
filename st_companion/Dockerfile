FROM node:22-bookworm-slim AS frontend
WORKDIR /ui
COPY package*.json ./
RUN npm ci --no-fund --no-audit
COPY language.js en.json frontend.js theme.css ha-theme.css ha-controls.js ./
RUN ./node_modules/.bin/esbuild frontend.js --bundle --minify '--external:/static/fonts/*' --outfile=ui.js
FROM python:3.13-slim-trixie
RUN python -m pip install --no-cache-dir --only-binary=:all: cryptography==51.0.1
RUN apt-get update && apt-get install -y --no-install-recommends libstdc++6 ca-certificates && rm -rf /var/lib/apt/lists/*
RUN set -eu; case "$(uname -m)" in x86_64) arch=x64; hash=0d5d870f161e07cf04767681c37d5738404bf50a22ea79643744037218d36cae;; aarch64) arch=arm64; hash=57623f90485ceacb7b7ff7c665846bc7b51223aaac2e5374821d58715b2be153;; *) exit 1;; esac; \
 python -c "import urllib.request;urllib.request.urlretrieve('https://github.com/SmartThingsCommunity/smartthings-cli/releases/download/%40smartthings%2Fcli%403.0.1/smartthings-linux-${arch}.tgz','/tmp/st.tgz')"; \
 echo "$hash  /tmp/st.tgz" | sha256sum -c -; tar -C /usr/local/bin -xzf /tmp/st.tgz smartthings; rm /tmp/st.tgz; chmod 755 /usr/local/bin/smartthings; smartthings --version; ln -s /bin/true /usr/local/bin/xdg-open
ENV HOME=/data/cli BROWSER=/bin/true PYTHONUNBUFFERED=1
WORKDIR /app
COPY *.py HA-LICENSE.md icon.png ./
COPY --from=frontend /ui/ui.js /ui/ui.css ./
CMD ["python","main.py"]
