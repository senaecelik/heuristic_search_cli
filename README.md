# Arama Algoritmalarında Sezgisel Fonksiyonların Performansa Etkisi

## Proje Amacı

CLI tabanlı bir grid ortamında BFS ve A* algoritmalarını çalıştırarak yol maliyeti, genişletilen düğüm sayısı ve çalışma süresi gibi metrikleri karşılaştırmak.

## Grid Sembolleri

| Sembol | Anlamı |
|--------|--------|
| `S` | Başlangıç noktası |
| `G` | Hedef noktası |
| `.` | Yürünebilir hücre |
| `#` | Engel |

## Kullanılan Algoritmalar

- **BFS** (Breadth-First Search – Genişlik Öncelikli Arama)
- **A*** (A-Star)

## A* Açıklaması

A* algoritması `f(n) = g(n) + h(n)` formülünü kullanır.

- **g(n):** Başlangıçtan mevcut düğüme kadar olan gerçek maliyettir.
- **h(n):** Mevcut düğümden hedefe olan tahmini maliyettir.
- **f(n):** Toplam tahmini maliyettir.

Bu projede `h(n)` için **Manhattan mesafesi** kullanılmıştır:

```
h(n) = |satır farkı| + |sütun farkı|
```

## Ölçülen Metrikler

| Metrik | Açıklama |
|--------|----------|
| **success** | Hedefe ulaşılıp ulaşılmadığı |
| **path cost** | Bulunan yolun toplam adım sayısı |
| **expanded nodes** | Algoritmanın işlediği düğüm sayısı |
| **elapsed time (ms)** | Aramanın milisaniye cinsinden süresi |
| **found path** | Başlangıçtan hedefe giden koordinat listesi |

## Kurulum

Kurulum gerekmez. Proje yalnızca Python standart kütüphanesini kullanır. Python 3.6 veya üzeri yeterlidir.

## Çalıştırma Komutları

```bash
python3 main.py bfs examples/grid1.txt
python3 main.py astar examples/grid1.txt
python3 main.py compare examples/grid1.txt
python3 main.py compare examples/grid2.txt
python3 main.py compare examples/grid3.txt
```

## Kısa Değerlendirme

BFS sezgisel bilgi kullanmadan arama yapar. A* ise `h(n)` sezgisel fonksiyonu sayesinde hedefe daha yönlü ilerler. Bu nedenle A* çoğu durumda BFS'e göre daha az düğüm genişletir.

## Proje Yapısı

```
heuristic_search_cli/
├── main.py
├── README.md
└── examples/
    ├── grid1.txt
    ├── grid2.txt
    └── grid3.txt
```
