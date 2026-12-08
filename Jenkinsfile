// Конвейер CI/CD демонстрационного сервиса AEF:
// сборка Docker-образа, тесты в контейнере, стейджинг с дымовыми тестами,
// ручное подтверждение и деплой на продакшн.
pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '20'))
        disableConcurrentBuilds()
    }

    environment {
        IMAGE        = 'aef-ci-demo'
        TAG          = "${env.BUILD_NUMBER}"
        NOTIFY_TO    = 'aef-ci@localhost'
        DEPLOY_TOKEN = credentials('aef-deploy-token')
    }

    stages {
        stage('Сборка образа') {
            steps {
                echo "Сборка ${IMAGE}:${TAG} из коммита ${env.GIT_COMMIT?.take(7)}"
                sh 'docker build --target runtime --build-arg APP_VERSION=$TAG -t $IMAGE:$TAG .'
                sh 'docker image ls $IMAGE:$TAG'
            }
        }

        stage('Тестирование образа') {
            steps {
                sh 'docker build --target test -t $IMAGE-test:$TAG .'
                sh '''
                    mkdir -p reports
                    docker rm -f $IMAGE-test-$TAG >/dev/null 2>&1 || true
                    set +e
                    docker run --name $IMAGE-test-$TAG $IMAGE-test:$TAG \
                        python -m pytest -q tests --junitxml=/tmp/junit.xml
                    rc=$?
                    set -e
                    docker cp $IMAGE-test-$TAG:/tmp/junit.xml reports/junit.xml
                    docker rm $IMAGE-test-$TAG >/dev/null
                    exit $rc
                '''
            }
            post {
                always { junit 'reports/junit.xml' }
            }
        }

        stage('Деплой на стейджинг') {
            steps {
                echo "Токен деплоя задан: ${DEPLOY_TOKEN ? 'да' : 'нет'}"
                sh 'chmod u+x deploy smoke-tests'
                sh './deploy staging $TAG'
            }
        }

        stage('Дымовые тесты стейджинга') {
            steps {
                sh './smoke-tests aef-staging staging'
            }
        }

        stage('Подтверждение') {
            steps {
                timeout(time: 1, unit: 'HOURS') {
                    input message: "Развернуть ${IMAGE}:${TAG} на продакшн?", ok: 'Развернуть'
                }
            }
        }

        stage('Деплой на продакшн') {
            steps {
                sh './deploy production $TAG'
                sh './smoke-tests aef-prod production'
            }
        }
    }

    post {
        always {
            echo "Сборка ${env.BUILD_NUMBER} завершена со статусом ${currentBuild.currentResult}"
        }
        success {
            echo "Образ ${IMAGE}:${TAG} работает на стейджинге и продакшне"
        }
        failure {
            echo 'Сборка провалилась, отправляю письмо'
            mail to: "${NOTIFY_TO}",
                 subject: "${env.JOB_NAME} – сборка № ${env.BUILD_NUMBER} провалилась",
                 body: "Подробности в консольном выводе: ${env.BUILD_URL}console"
        }
        fixed {
            mail to: "${NOTIFY_TO}",
                 subject: "${env.JOB_NAME} – сборка № ${env.BUILD_NUMBER} снова успешна",
                 body: "Конвейер восстановлен: ${env.BUILD_URL}"
        }
        cleanup {
            sh 'docker image rm $IMAGE-test:$TAG >/dev/null 2>&1 || true'
            cleanWs()
        }
    }
}
