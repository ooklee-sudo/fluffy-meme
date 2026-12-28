#!/bin/sh
# Public data only: GoEmotions with single-rater codes (Demszky et al., 2020) and 15 observational data sets from Rdatasets.
mkdir -p data; cd data
for i in 1 2 3; do curl -s -L -o go$i.csv https://storage.googleapis.com/gresearch/goemotions/data/full_dataset/goemotions_$i.csv; done
for p in wooldridge/wage1 wooldridge/wage2 wooldridge/hprice1 wooldridge/gpa1 wooldridge/bwght wooldridge/ceosal1 wooldridge/mroz wooldridge/meap93 AER/CASchools AER/CPS1985 AER/HousePrices AER/TeachingRatings carData/Salaries ISLR/Hitters ISLR/College; do curl -s -L -o $(echo $p | tr / _).csv https://vincentarelbundock.github.io/Rdatasets/csv/$p.csv; done
