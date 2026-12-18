# Requirements

## Users

- MR
- LW
- TS
- CG
- RS

## Requirements

A tableview. It should contain an entry for each device we have and give information about which firmware was installed, for which client it is and the config.

## Plan

- read inventree plugin docs
- Ask RS how to setup test server for creating and debugging plugins
- create with plugin-creator tool blue print
- deploying minimal example on test server
- start developing
- read maritime docs

## Misc

- You have to run `npm run build`to create the static files.
Mit VPN verbinden: `sudo openvpn --config ~/Documents/Arbeit/usePAT_OpenVPN.ovpn`
Mit server verbinden: `ssh -p55522 <USER>@192.168.1.120`
In `/volume1/docker/inventree` liegt alles für den SErver.
`./build/DockerFile` enthält die Dockerfile, über die auch Plugins installiert werden. 
Das Plugin muss auf github verfügbar sein. Da es von dort runtergezogen wird via pip install.
man braucht sudo Rechte um den server neu zu starten.
```
docker compose down
```
```
docker compose up -d --build --force-recreate
```
