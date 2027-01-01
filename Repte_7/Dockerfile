FROM ubuntu:26.10

RUN apt-get update && apt-get install -y openssh-server sudo python3 vim findutils \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash UOCTuber && \
    echo "UOCTuber:123456" | chpasswd && \
    echo "UOCTuber ALL=(ALL) NOPASSWD: /usr/bin/vim" >> /etc/sudoers

COPY flag.txt /root/flag.txt

RUN chmod 600 /root/flag.txt && \
    chown root:root /root/flag.txt

RUN mkdir -p /var/run/sshd && \
    echo 'PermitRootLogin no' >> /etc/ssh/sshd_config && \
    echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 22

ENTRYPOINT ["/entrypoint.sh"]
