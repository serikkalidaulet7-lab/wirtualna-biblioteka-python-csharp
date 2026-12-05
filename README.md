# Wirtualna biblioteka

Prosty program konsolowy pokazujący klasy i obiekty w Pythonie oraz C#. Program pozwala dodać książki i czytelników, wypożyczyć książkę, zwrócić ją i zachować historię wypożyczeń.

## Klasy

- `Book` przechowuje identyfikator, tytuł, autora i informację o dostępności.
- `Member` przechowuje identyfikator i nazwę czytelnika.
- `Loan` łączy książkę z czytelnikiem oraz zapisuje daty wypożyczenia i zwrotu.
- `Library` zarządza katalogiem, czytelnikami i wypożyczeniami.

Program zgłasza błąd, gdy próbujemy wypożyczyć niedostępną książkę, użyć nieznanego identyfikatora albo zwrócić książkę bez aktywnego wypożyczenia.

## Python

Wymagany jest Python 3.10 lub nowszy.

```bash
cd python
python3 library.py
```

Testy:

```bash
python3 -m unittest -v
```

## C#

Wymagany jest .NET 8 SDK.

```bash
cd csharp
dotnet run
```

## Przykładowy przebieg

```text
Wypożyczono: Hobbit dla Anny Kowalskiej.
Czy książka jest dostępna? False
Zwrócono: Hobbit.
Czy książka jest dostępna? True
Liczba zapisanych wypożyczeń: 1
```

Daty wypożyczenia i zwrotu są pobierane z bieżącego dnia, więc nie są wypisywane w tym przykładzie.
