# Fixed Caesar cipher version for debugger practice

def getDoubleAlphabet(alphabet):
    doubleAlphabet = alphabet + alphabet
    return doubleAlphabet

def getMessage():
    stringToEncrypt = input("Please enter a message to encrypt: ")
    return stringToEncrypt

def getCipherKey():
    shiftAmount = input("Please enter a key (whole number from 1-25): ")
    return int(shiftAmount)

def encryptMessage(message, cipherKey, alphabet):
    encryptedMessage = ""
    uppercaseMessage = message.upper()

    for currentCharacter in uppercaseMessage:
        position = alphabet.find(currentCharacter)

        if currentCharacter in alphabet[:26]:
            newPosition = position + cipherKey
            encryptedMessage = encryptedMessage + alphabet[newPosition]
        else:
            encryptedMessage = encryptedMessage + currentCharacter

    return encryptedMessage

def decryptMessage(message, cipherKey, alphabet):
    decryptKey = -1 * cipherKey
    return encryptMessage(message, decryptKey, alphabet)

def runCaesarCipherProgram():
    myAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    myAlphabet2 = getDoubleAlphabet(myAlphabet)

    myMessage = getMessage()
    myCipherKey = getCipherKey()

    myEncryptedMessage = encryptMessage(myMessage, myCipherKey, myAlphabet2)
    print("Encrypted Message:", myEncryptedMessage)

    myDecryptedMessage = decryptMessage(myEncryptedMessage, myCipherKey, myAlphabet2)
    print("Decrypted Message:", myDecryptedMessage)

runCaesarCipherProgram()
