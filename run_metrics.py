# run_metrics.py
import subprocess
import time
import json
import re
from datetime import datetime
from pathlib import Path

"""Ejecuta tests y recopila métricas de Coverage y Build Time"""


class MetricsRunner:

    def __init__(self):
        self.project_root = Path(__file__).parent
        self.metrics = {
            'timestamp': datetime.now().isoformat(),
            'build_time': {},
            'coverage': {},
            'test_results': {}
        }

    # Ejecuta tests midiendo tiempo y capturando coverage
    def run_tests_with_metrics(self):
        print("🚀 Ejecutando tests con métricas...")

        # Medir tiempo de ejecución
        start_time = time.time()

        try:
            # Ejecutar pytest con coverage
            result = subprocess.run([
                'pytest',
                'tests/',
                '--cov=src',
                '--cov-report=term-missing',
                '--cov-report=html',
                '-v'
            ], capture_output=True, text=True, cwd=self.project_root)

            end_time = time.time()
            build_time = end_time - start_time

            # Procesar resultados
            self._process_coverage_data(result.stdout)
            self._process_test_results(result.stdout)
            self.metrics['build_time'] = {
                'total_seconds': round(build_time, 3),
                'status': self._evaluate_build_time(build_time)
            }

            # Mostrar resultados
            self._print_results()

            # Guardar métricas en archivo JSON
            self._save_metrics()

            return True

        except Exception as e:
            print(f"❌ Error ejecutando tests: {e}")
            return False

    def _process_coverage_data(self, output):
        """Procesa los datos de coverage del output"""
        coverage_match = re.search(r'TOTAL\s+(\d+)\s+(\d+)\s+(\d+)%\s*', output)
        if coverage_match:
            total_lines = int(coverage_match.group(1))
            missed_lines = int(coverage_match.group(2))
            coverage_percent = int(coverage_match.group(3))

            self.metrics['coverage'] = {
                'total_lines': total_lines,
                'missed_lines': missed_lines,
                'coverage_percent': coverage_percent,
                'status': self._evaluate_coverage(coverage_percent)
            }

    def _process_test_results(self, output):
        """Procesa los resultados de los tests"""
        tests_passed = len(re.findall(r'PASSED', output))
        tests_failed = len(re.findall(r'FAILED', output))
        tests_error = len(re.findall(r'ERROR', output))

        total_tests = tests_passed + tests_failed + tests_error

        self.metrics['test_results'] = {
            'total': total_tests,
            'passed': tests_passed,
            'failed': tests_failed,
            'error': tests_error
        }

    def _evaluate_coverage(self, coverage_percent):
        """Evalúa el porcentaje de coverage"""
        if coverage_percent >= 90:
            return "EXCELENTE"
        elif coverage_percent >= 80:
            return "BUENO"
        elif coverage_percent >= 70:
            return "ACEPTABLE"
        else:
            return "INSUFICIENTE"

    def _evaluate_build_time(self, build_time):
        """Evalúa el tiempo de build"""
        if build_time < 5:
            return "EXCELENTE"
        elif build_time < 10:
            return "BUENO"
        elif build_time < 30:
            return "ACEPTABLE"
        else:
            return "LENTO"

    def _print_results(self):
        """Imprime los resultados de forma legible"""
        print("\n" + "=" * 50)
        print("📊 RESULTADOS DE MÉTRICAS")
        print("=" * 50)

        print(f"📅 Timestamp: {self.metrics['timestamp']}")

        print(f"\n⏱️  BUILD TIME:")
        print(f"  - Tiempo total: {self.metrics['build_time']['total_seconds']}s")
        print(f"  - Estado: {self.metrics['build_time']['status']}")

        print(f"\n✅ CODE COVERAGE:")
        print(
            f"  - Líneas cubiertas: {self.metrics['coverage'].get('total_lines', 0) - self.metrics['coverage'].get('missed_lines', 0)}/{self.metrics['coverage'].get('total_lines', 0)}")
        print(f"  - Porcentaje: {self.metrics['coverage'].get('coverage_percent', 0)}%")
        print(f"  - Estado: {self.metrics['coverage'].get('status', 'N/A')}")

        print(f"\n🧪 RESULTADOS DE TESTS:")
        print(f"  - Total tests: {self.metrics['test_results'].get('total', 0)}")
        print(f"  - Pasados: {self.metrics['test_results'].get('passed', 0)}")
        print(f"  - Fallados: {self.metrics['test_results'].get('failed', 0)}")
        print(f"  - Errores: {self.metrics['test_results'].get('error', 0)}")
        print("=" * 50)

    def _save_metrics(self):
        """Guarda las métricas en un archivo JSON"""
        with open('metrics.json', 'w') as f:
            json.dump(self.metrics, f, indent=2)
        print("💾 Métricas guardadas en 'metrics.json'")


if __name__ == "__main__":
    runner = MetricsRunner()
    runner.run_tests_with_metrics()