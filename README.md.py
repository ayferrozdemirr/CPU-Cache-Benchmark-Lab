##Proje Hakkında

Bu proje, bilgisayar ağları (networking) temellerini ve *Client-Server* mimarisini pratikte anlamak amacıyla hazırlanmıştır. Uygulama, istemci (client) ve sunucu (server) arasındaki çift yönlü veri akışını güvenilir bir TCP bağlantısı üzerinden gerçekleştirir.

###Key Features
* *TCP/IP Bağlantısı:* Veri kaybını önleyen güvenilir soket haberleşmesi.
* *Multi-Threading Desteği:* threading kütüphanesi sayesinde aynı anda birden fazla client sunucuya bağlanabilir ve işlem yapabilir.
* *Çift Yönlü İletişim:* Client tarafından gönderilen mesajlar sunucuya ulaşır, sunucu mesajı işleyip otomatik onay/yanıt döner.

---

##Mimari ve Çalışma Mantığı

1. *Server (server.py):* Belirlenen IP (127.0.0.1) ve Port (65432) üzerinde soket dinlemesini başlatır. Gelip bağlanan her bir istemci için yeni bir thread oluşturur.
2. *Client (client.py):* Sunucuya bağlanır ve kullanıcıdan aldığı girdileri bayt formatına çevirerek (encode) TCP soketi üzerinden sunucuya iletir.