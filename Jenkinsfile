pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                echo 'Verificando que el código compila...'
                sh 'python3 -m py_compile main.py utils.py'
            }
        }
        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias...'
                sh 'python3 -m unittest discover -v'
            }
        }
        stage('Analyze') {
            steps {
                echo 'Buscando credenciales escritas en el código...'
                sh '''
                    if grep -rnEi "(password|secret|api_key)[[:space:]]*=" --include=*.py . ; then
                        echo "Posibles credenciales en el código"; exit 1
                    else
                        echo "Análisis OK"
                    fi
                '''
            }
        }
        stage('Deploy') {
            steps {
                echo 'Desplegando en entorno de pruebas (simulado)'
            }
        }
    }
}