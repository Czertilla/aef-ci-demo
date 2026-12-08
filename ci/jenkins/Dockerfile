# Jenkins с клиентом Docker: сборки обращаются к Docker хоста через сокет.
FROM jenkins/jenkins:lts-jdk21
USER root
COPY --from=docker:28-cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:28-cli /usr/local/libexec/docker/cli-plugins/docker-buildx /usr/local/libexec/docker/cli-plugins/docker-buildx
