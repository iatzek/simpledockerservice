# start with debian-stable
FROM debian:trixie-slim

# install basic python environment
# and create directories for the service and data
RUN export export DEBIAN_FRONTEND=noninteractive && \
    apt-get update && \
    apt-get install -y tzdata && \
    ln -fs /usr/share/zoneinfo/Europe/Warsaw /etc/localtime && \
    dpkg-reconfigure --frontend noninteractive tzdata && \
    apt-get install -y python3-pip && \
    apt-get clean && (rm -f /var/lib/apt/lists/* || true) && \
    mkdir -p /data /opt/service

# set current dir [on container site] to
WORKDIR /opt/service
# copy from host site to current dir on container site
COPY src/service.py requirements.txt ./

# 1. In Debian, we could do apt-get install python3-flask
# 2. We could also use venv, although there is not much point
# 3. ... so --break-system-packages
RUN pip install --break-system-packages -r requirements.txt && \
    chmod +x service.py
ENV DB=/data/messagesd.db
EXPOSE 10101
ENTRYPOINT ["/opt/service/service.py"]
