#!/bin/bash

echo "=== CALCULADORA ==="

echo "Digite o primeiro número:"
read num1

echo "Digite o segundo número:"
read num2

echo "1-Soma 2-Sub 3-Mult 4-Div"
read op

if [ "$op" -eq 1 ]; then
echo $((num1 + num2))

elif [ "$op" -eq 2 ]; then
echo $((num1 - num2))

elif [ "$op" -eq 3 ]; then
echo $((num1 * num2))

elif [ "$op" -eq 4 ]; then
echo $((num1 / num2))

else
echo "Opção inválida"
fi