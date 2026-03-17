from test_helper import check_samples
import task

def test_answer():
    # task.py içindeki 'toplam' değişkenini kontrol eder
    if hasattr(task, 'toplam'):
        if task.toplam == 30:
            return True
    return False

if __name__ == '__main__':
    # Eklentinin testi çalıştırmasını sağlar
    check_samples()





