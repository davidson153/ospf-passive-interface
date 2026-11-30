# MikroTik CRS326-24G-2S+, RouterOS 7.x
# Ключевые команды эксперимента. Пользовательский сегмент 192.168.10.0/24.

# ---------- Исходное состояние ----------
/routing ospf instance add name=default router-id=1.1.1.1
/routing ospf area add name=backbone area-id=0.0.0.0 instance=default
/routing ospf interface-template add area=backbone networks=192.168.10.0/24
# Результат: 13 Hello за 120 с, интервал ~10 с, 78 байт.

# ---------- passive-interface ----------
# В RouterOS 7 passive - флаг без значения.
# Вариант passive=yes отвергается с ошибкой "expected end of command".
/routing ospf interface-template set [find networks=192.168.10.0/24] passive
# Результат: 0 Hello за 120 с.

# ---------- Дополнительная мера (в статье рекомендована, в эксперименте не проверялась) ----------
# Запрет исходящего OSPF в пользовательский порт, <USER_PORT> - порт в сторону пользователей
# /ip firewall filter add chain=output protocol=ospf out-interface=<USER_PORT> action=drop
