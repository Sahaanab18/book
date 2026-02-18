pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/your-username/your-repo.git'
            }
        }

        stage('Show Files') {
            steps {
                bat 'dir'
            }
        }

    }
}
 //pipeline2

pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                // This pulls your NeonGlass Clock code [cite: 21, 24]
                git 'https://github.com/rithuLOQ/neonglass-clock.git'
            }
        }
        stage('Print Directory') {
            steps {
                // This prints the current directory on your Lenovo LOQ [cite: 26, 28]
                bat 'cd'
            }
        }
    }
}

//pipeline3

pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/your-username/your-repo.git'
            }
        }

        stage('Print Message') {
            steps {
                echo 'Hello! Jenkins Pipeline executed successfully'
            }
        }

    }
}


//pipeline4

pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/your-username/your-repo.git'
            }
        }

        stage('Create File') {
            steps {
                bat 'echo This file is created by Jenkins > demo.txt'
            }
        }

    }
}
  //pipeline5

pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/your-username/your-repo.git'
            }
        }

        stage('Read File') {
            steps {
                bat 'type README.md'
            }
        }

    }
}
