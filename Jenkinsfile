pipeline {
  agent any

  environment {
    DOCKERHUB_CREDENTIALS = 'dockerhub-creds'
    DOCKER_REPO = 'naagsnaagi/python_cicd'
  }

  stages {

    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Set Image Tag') {
      steps {
        script {
          IMAGE_TAG = sh(returnStdout: true, script: "git rev-parse --short HEAD").trim()
          env.IMAGE_TAG = IMAGE_TAG
        }
      }
    }

    stage('Build Docker Image') {
      steps {
        sh "docker build -t ${DOCKER_REPO}:${IMAGE_TAG} -t ${DOCKER_REPO}:latest ."
      }
    }

    stage('Push to DockerHub') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
          sh '''
            echo "$DH_PASS" | docker login -u "$DH_USER" --password-stdin
            docker push ${DOCKER_REPO}:${IMAGE_TAG}
            docker push ${DOCKER_REPO}:latest
          '''
        }
      }
    }

    stage('Deploy to EC2 via SSH') {
      steps {
        sshagent(['deploy-ssh']) {
          sh """
            ssh -o StrictHostKeyChecking=no ubuntu@localhost '
              docker pull ${DOCKER_REPO}:${IMAGE_TAG}
              docker stop python_cicd || true
              docker rm python_cicd || true
              docker run -d --name python_cicd -e IMAGE_TAG=${IMAGE_TAG} -p 80:5000 ${DOCKER_REPO}:${IMAGE_TAG}
            '
          """
        }
      }
    }
  }

  post {
    success {
      echo "Deployment successful: ${DOCKER_REPO}:${IMAGE_TAG}"
    }
    failure {
      echo "Build failed — check console output."
    }
  }
}
