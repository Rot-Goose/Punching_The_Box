FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-server \
    sudo \
    procps \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash uoc && \
    echo "uoc:uoc2026" | chpasswd
    
RUN echo "flag{r00t_4cc3ss_gr4nt3d}" > /root/flag.txt && \
    chmod 600 /root/flag.txt
    
RUN chmod u+s /usr/bin/find

RUN mkdir -p /var/run/sshd && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin no/' /etc/ssh/sshd_config && \
    echo "AllowUsers uoc" >> /etc/ssh/sshd_config

EXPOSE 22

CMD ["/usr/sbin/sshd", "-D", "-e"]
