# Pin Python to the version pyproject.toml allows (>=3.13,<3.14). debian:sid
# moved its python3 to 3.14, which made `poetry install` fail.
FROM python:3.13-slim-trixie

# Use the PSU Debian mirror for the main archive (security updates stay upstream).
RUN sed -i 's|^URIs: http://deb.debian.org/debian$|URIs: http://mirrors.psu.ac.th/debian|' \
	/etc/apt/sources.list.d/debian.sources

RUN apt-get update \
	&& apt-get upgrade -y \
	&& apt-get install -y --no-install-recommends build-essential locales npm \
	&& rm -rf /var/lib/apt/lists/*

RUN sed -i '/th_TH.UTF-8/s/^# //g' /etc/locale.gen && locale-gen
ENV LANG=th_TH.UTF-8
ENV LANGUAGE=th_TH:en
# ENV LC_ALL th_TH.UTF-8

RUN python3.13 -m venv /venv
ENV PYTHON=/venv/bin/python3
RUN $PYTHON -m pip install wheel poetry gunicorn

WORKDIR /app/clients/banchi-client
ADD clients/banchi-client /app/clients/banchi-client

RUN . /venv/bin/activate \
	&& poetry config virtualenvs.create false \
	&& poetry install --no-interaction --only main



WORKDIR /app
COPY banchi/cmd /app/banchi/cmd
COPY poetry.lock pyproject.toml /app/
RUN . /venv/bin/activate \
	&& poetry install --no-interaction --only main

COPY banchi/web/static/package.json banchi/web/static/package-lock.json banchi/web/static/
RUN npm install --prefix banchi/web/static



COPY . /app

# EXPOSE 9000
# ENTRYPOINT [ "/venv/bin/gunicorn",  "-w", "5", "--threads", "5", "--bind", "0.0.0.0:9000", "--worker-class", "uvicorn.workers.UvicornWorker", "--timeout", "600", "--keep-alive", "10", "banchiapi.main:get_application"]
