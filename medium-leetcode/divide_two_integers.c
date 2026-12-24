#include <limits.h>
#include <stdbool.h>
#include <stdlib.h>

int divide(int dividend, int divisor) {
    // Özel durum: INT_MIN / -1 taşmaya sebep olur (2147483648 olur ama int'e sığmaz)
    if (dividend == INT_MIN && divisor == -1) {
        return INT_MAX;
    }

    // İşareti belirle
    bool isNegative = (dividend < 0) ^ (divisor < 0);

    // Taşmayı önlemek için sayıları long long tipine al ve mutlak değerlerini kullan
    long long lDividend = llabs((long long)dividend);
    long long lDivisor = llabs((long long)divisor);
    
    long long quotient = 0;

    // Hızlı bölme (Bit Shifting - İsteğe bağlı ama önerilir)
    // Çıkarma yöntemi yerine daha hızlıdır
    while (lDividend >= lDivisor) {
        long long temp = lDivisor, multiple = 1;
        while (lDividend >= (temp << 1)) {
            temp <<= 1;
            multiple <<= 1;
        }
        lDividend -= temp;
        quotient += multiple;
    }

    // İşareti uygula
    if (isNegative) quotient = -quotient;

    // Sınırları kontrol et
    if (quotient > INT_MAX) return INT_MAX;
    if (quotient < INT_MIN) return INT_MIN;

    return (int)quotient;
}