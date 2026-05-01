def cifra_cesar(texto, deslocamento):
    resultado = ""

    for caractere in texto: # Itera sobre cada caractere na string de entrada
        if caractere.isalpha():  # Verifica se o caractere é uma letra (maiúscula ou minúscula)
            base = ord('A') if caractere.isupper() else ord('a') # Define a base para letras maiúsculas ou minúsculas
            novo_caractere = chr((ord(caractere) - base + deslocamento) % 26 + base)# Calcula o novo caractere cifrado usando a fórmula da cifra de César
            resultado += novo_caractere # Adiciona o novo caractere cifrado ao resultado
        else:
            resultado += caractere # Se o caractere não for uma letra, ele é adicionado ao resultado sem alteração

    return resultado


def decifra_cesar(texto, deslocamento): # Define a função de decifração da cifra de César, que recebe o texto cifrado e o deslocamento usado para cifrar
    return cifra_cesar(texto, -deslocamento) # A função de decifração é simplesmente a função de cifração com o deslocamento negativo, o que reverte o processo de cifração


mensagem = input("Digite a mensagem: ")  # Solicita ao usuário que digite a mensagem a ser criptografada
chave = int(input("Digite o deslocamento: ")) # Solicita ao usuário que digite o deslocamento (chave) para a cifra de César

criptografada = cifra_cesar(mensagem, chave) # Criptografa a mensagem usando a cifra de César
descriptografada = decifra_cesar(criptografada, chave) # Descriptografa a mensagem usando a mesma chave

print("Mensagem criptografada:", criptografada)
print("Mensagem descriptografada:", descriptografada)