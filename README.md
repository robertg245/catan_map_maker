Both map maker python files brute-force generate maps for the board game Catan to ensure a fair, unbiased map is used. Both python codes for the classic
and extended version follow similar rules to each other to ensure that the map generated is not too unbalanced toward a particular play-style or resource type.
The map maker for the classic variant ought to run natively on any python interpreter or IDE; however, the one for the extended version needs
the added "useful_module" module which utilizes certain custom-made functions, which can be found in the repo.

Rules for the classic version:
First, a 2 and a 12 cannot be on the same resource type.
Second, an 8 or a 6 cannot be right next to each other (both of which are referred to as red numbers).
Third, a certain resource cannot have more than one red number.
Fourth, there cannot be more than two of the same type of resource next to each other (otherwise known as "globs"). These rules ensure that a fair map is generated; however, it does not account for trade ports nor the distributions of other numbers besides 8, 6, 2, and 12.

Rules for the extended version:
First, no 6s or 8s can be right next to each other.
Second, no 2s or 12s can be right next to each other.
Third, a resource type cannot have more than 2 6s or 8s (known as red numbers), which guarantees that every resource gets at least one.
Fourth, there can be no groupings of resource tiles more than 3 can occur.
