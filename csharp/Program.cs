using System;
using System.Collections.Generic;

namespace VirtualLibrary;

public class Book
{
    public string Id { get; }
    public string Title { get; }
    public string Author { get; }
    public bool IsAvailable { get; private set; } = true;

    public Book(string id, string title, string author)
    {
        Id = id;
        Title = title;
        Author = author;
    }

    internal void MarkBorrowed()
    {
        IsAvailable = false;
    }

    internal void MarkReturned()
    {
        IsAvailable = true;
    }
}

public class Member
{
    public string Id { get; }
    public string Name { get; }

    public Member(string id, string name)
    {
        Id = id;
        Name = name;
    }
}

public class Loan
{
    public Book Book { get; }
    public Member Member { get; }
    public DateTime BorrowedOn { get; }
    public DateTime? ReturnedOn { get; private set; }
    public bool IsActive => ReturnedOn is null;

    public Loan(Book book, Member member, DateTime borrowedOn)
    {
        Book = book;
        Member = member;
        BorrowedOn = borrowedOn;
    }

    internal void MarkReturned(DateTime returnedOn)
    {
        if (!IsActive)
        {
            throw new InvalidOperationException("To wypożyczenie jest już zamknięte.");
        }

        ReturnedOn = returnedOn;
        Book.MarkReturned();
    }
}

public class Library
{
    private readonly Dictionary<string, Book> _books = new();
    private readonly Dictionary<string, Member> _members = new();
    private readonly List<Loan> _loans = new();

    public IReadOnlyList<Loan> Loans => _loans.AsReadOnly();

    public void AddBook(Book book)
    {
        if (_books.ContainsKey(book.Id))
        {
            throw new InvalidOperationException("Książka o takim ID już istnieje.");
        }

        _books.Add(book.Id, book);
    }

    public void RegisterMember(Member member)
    {
        if (_members.ContainsKey(member.Id))
        {
            throw new InvalidOperationException("Czytelnik o takim ID już istnieje.");
        }

        _members.Add(member.Id, member);
    }

    public Loan BorrowBook(string bookId, string memberId)
    {
        if (!_books.TryGetValue(bookId, out Book? book))
        {
            throw new InvalidOperationException("Nie znaleziono książki.");
        }

        if (!_members.TryGetValue(memberId, out Member? member))
        {
            throw new InvalidOperationException("Nie znaleziono czytelnika.");
        }

        if (!book.IsAvailable)
        {
            throw new InvalidOperationException("Ta książka jest już wypożyczona.");
        }

        book.MarkBorrowed();
        Loan loan = new(book, member, DateTime.Today);
        _loans.Add(loan);
        return loan;
    }

    public Loan ReturnBook(string bookId)
    {
        foreach (Loan loan in _loans)
        {
            if (loan.Book.Id == bookId && loan.IsActive)
            {
                loan.MarkReturned(DateTime.Today);
                return loan;
            }
        }

        throw new InvalidOperationException("Nie ma aktywnego wypożyczenia tej książki.");
    }
}

public static class Program
{
    public static void Main()
    {
        Library library = new();
        Book book = new("B001", "Hobbit", "J.R.R. Tolkien");
        Member member = new("M001", "Anna Kowalska");
        library.AddBook(book);
        library.RegisterMember(member);

        Loan loan = library.BorrowBook(book.Id, member.Id);
        Console.WriteLine($"Wypożyczono: {loan.Book.Title} dla {loan.Member.Name}.");
        Console.WriteLine($"Czy książka jest dostępna? {book.IsAvailable}");

        library.ReturnBook(book.Id);
        Console.WriteLine($"Zwrócono: {book.Title}.");
        Console.WriteLine($"Czy książka jest dostępna? {book.IsAvailable}");
        Console.WriteLine($"Liczba zapisanych wypożyczeń: {library.Loans.Count}");
    }
}
