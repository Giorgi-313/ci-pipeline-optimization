# LogLab - CI Pipeline Optimization

## პროექტის შესახებ

პროექტის მიზანია CI Pipeline-ის მუშაობის შესწავლა და მისი
ოპტიმიზაცია Cache-ისა და პარალელური Job-ების გამოყენებით.

ექსპერიმენტისთვის შევქმენი პატარა Python აპლიკაცია სახელად LogLab,
რომელიც HTTP ლოგებს კითხულობს და სტატუსკოდების მიხედვით
სტატისტიკას აბრუნებს JSON ფორმატში.

აპლიკაცია განასხვავებს 1xx, 2xx, 3xx, 4xx და 5xx სტატუსკოდებს,
ასევე ამოიცნობს არასწორ ჩანაწერებს.

## გამოყენებული ტექნოლოგიები

- Python 3.15.2
- Git
- GitHub Actions
- pytest
- Ruff
- pip
- YAML
- zipapp

## Repository-ის სტრუქტურა

- app/ - აპლიკაციის საწყისი კოდი
- tests/ - Unit და CLI ტესტები
- .github/workflows/ - CI Pipeline-ების კონფიგურაცია
- requirements.lock - დამოკიდებულებები და მათი ვერსიები
- sample.log - საცდელი ლოგების ფაილი
- measurements.csv - გაზომვების შედეგები
- .gitignore - Git-იდან გამორიცხული ფაილები

## გაშვების ინსტრუქცია

ვირტუალური გარემოს შექმნა Windows-ზე:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
```

აპლიკაციის გაშვება:

```powershell
.\.venv\Scripts\python.exe app sample.log
```

ტესტირება და კოდის შემოწმება:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
.\.venv\Scripts\python.exe -m ruff check app tests
```

პროგრამის აწყობა და გაშვება:

```powershell
.\.venv\Scripts\python.exe -m zipapp app -o loglab.pyz
.\.venv\Scripts\python.exe loglab.pyz sample.log
```

## Baseline Pipeline

საწყის Pipeline-ში ყველა ეტაპი ერთ Job-ში თანმიმდევრულად
სრულდება:

Checkout -> Setup -> Install -> Lint -> Unit Tests -> CLI Tests -> Build

დამოკიდებულებები ყოველ გაშვებაზე Cache-ის გარეშე ინსტალირდება.

## Optimized Pipeline

გაუმჯობესებულ ვერსიაში გამოვიყენე Dependency Cache და
სამი დამოუკიდებელი Job.

- lint-unit - კოდის შემოწმება და Unit ტესტები
- cli - CLI ტესტები
- build - აპლიკაციის აწყობა

lint-unit და cli დამოუკიდებლად მუშაობს. Build იწყება
მხოლოდ ორივე Job-ის წარმატებით დასრულების შემთხვევაში.

Cache-ში ინახება pip-ის მიერ გადმოწერილი პაკეტები.
Cache key შედგება ოპერაციული სისტემის, Python-ის ვერსიის,
Job-ის სახელისა და requirements.lock ფაილის ჰეშისგან.

დამოკიდებულებების ცვლილების შემთხვევაში იცვლება Cache key-ც.

## ექსპერიმენტის შედეგები

ორივე Pipeline სამჯერ გავუშვი ხელით, ერთსა და იმავე
Ubuntu 24.04 გარემოში, Python 3.15.2-ის გამოყენებით.

| გაშვება | Baseline | Optimized |
|---------|----------|-----------|
| Run 1   | 16 წმ    | 41 წმ     |
| Run 2   | 16 წმ    | 26 წმ     |
| Run 3   | 13 წმ    | 33 წმ     |
| მედიანა | 16 წმ    | 33 წმ     |

თითოეული ეტაპის დეტალური დროები მოცემულია measurements.csv ფაილში.

lint-unit Job-ის პირველ გაშვებაზე დაფიქსირდა Cache Miss,
ხოლო მეორე გაშვებაზე Cache Hit.

ამ ექსპერიმენტში ოპტიმიზებულმა Pipeline-მა საწყისზე მეტი
დრო მოითხოვა. ამის სავარაუდო მიზეზია აპლიკაციის სიმცირე
და რამდენიმე დამოუკიდებელი Runner-ის მომზადებისთვის
საჭირო დამატებითი დრო.

გაუმჯობესების პროცენტი:

(16 - 33) / 16 * 100 = -106.25%

## Quality Gate

Quality Gate-ის შესამოწმებლად შევქმენი quality-gate-demo Branch,
რომელშიც განზრახ შევცვალე ერთი Unit ტესტის მოსალოდნელი შედეგი.

შედეგად lint-unit Job ჩავარდა, CLI ტესტები წარმატებით
დასრულდა, ხოლო Build აღარ შესრულდა.

ამ ექსპერიმენტით დავადასტურე, რომ პარალელიზაციის შემდეგაც
ხარისხის კონტროლი შენარჩუნებულია.

## დასკვნა

პროექტის შესრულებისას დავინახე, რომ Cache-ისა და
პარალელიზაციის გამოყენება ყოველთვის არ ამცირებს
Pipeline-ის შესრულების დროს.

ოპტიმიზაციის ეფექტიანობა დამოკიდებულია პროექტის ზომაზე,
ტესტების ხანგრძლივობასა და Runner-ებისთვის საჭირო რესურსებზე.

უფრო დიდი პროექტის შემთხვევაში მიღებული შედეგი შესაძლოა
განსხვავებული ყოფილიყო.

## გამოყენებული წყაროები

- [GitHub Actions - Dependency caching](https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching)
- [GitHub Actions - Using jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-jobs)