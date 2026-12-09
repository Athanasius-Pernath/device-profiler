# Device Profiler

Attempt to analyze and create metrics of network traffic from various sources.

Ideally use machine learning to classify devices, based on the criteria like:

- Mean packet size	
- Median packet size
- Outgoing traffic ratio
- TCP ratio
- UDP ratio
- DNS ratio	
- ARP ratio
- Unique destination IPs	
- Unique destination ports
- Median interval between packets

Sources include pcap, json, kismet rest api.  This could also be configured to use Kismets pcap stream rather than offline pcap files (todo add diff layer recognition like Dot15d4 for zigbee)

TODO kismet .sqlite databases

Use analyzer to analyse network behavior over custom time intervals (snapshot) - may help to determine inter-device correlation or profile device type.

Use kismet api to get a device inventory

Use feature extractor on a pcap file with devices from the inventory to create a device fingerprint

Comparator allows calculation of distance between two device fingerprints (currently just from pcap source)


# Notes:

- use kismet api keys to query kismet rest api > create in webui
- export KISMET_API_KEY=
- test keys
curl -i --cookie "KISMET=$KISMET_API_KEY" http://kismet-ip:2501/devices/last-time/0/devices.json

other kismet api calls https://www.kismetwireless.net/docs/api/devices/

- pip install kismet-rest version from 2020 so cannot use api keys > install from git repo
git+https://github.com/kismetwireless/python-kismet-rest.git
... also does not work -> use request library

#### Notes on Kismet and Bluetooth PAN
since monitor mode for Kismet restricts access via Wifi to the device running it, a different type of connection is required to query the API remotely.

To use Bluetooth PAN:

On Kismet server
```
sudo nmcli connection add type bluetooth \
    con-name kismet-pan \
    autoconnect no \
    ifname btnap0 \
    bluetooth.type nap \
    ipv4.method shared \
    ipv4.addresses <some-unused-ip-range>/24 \
    ipv6.method disabled

sudo nmcli connection up kismet-pan
```
pair the devices

on client:
```
sudo nmcli connection add type bluetooth \
    con-name kismet-client \
    autoconnect no \
    bluetooth.type panu \
    bluetooth.bdaddr <addr-server> \
    ipv4.method auto \
    ipv4.never-default yes \
    ipv6.method disabled

sudo nmcli connection up kismet-client
```

On reboot activate both connections
