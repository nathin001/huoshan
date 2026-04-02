# Deploy (systemd)

## 1) Copy template and edit secrets

```bash
cp deploy/huoshan.service.example huoshan.service
# edit huoshan.service and fill real AK/SK/PROXY_AUTH_KEY and python path
```

## 2) Install to systemd default path

```bash
sudo cp huoshan.service /etc/systemd/system/huoshan.service
sudo systemctl daemon-reload
sudo systemctl enable huoshan
sudo systemctl start huoshan
```

## 3) Check status / logs

```bash
sudo systemctl status huoshan
sudo journalctl -u huoshan -f
```

## 4) Update code later

```bash
cd /root/huoshan
git pull
sudo systemctl restart huoshan
```
