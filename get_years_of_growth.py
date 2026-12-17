def get_years_of_growth(population, targetpopulation, growthrate, netmigration):

    years = 0
    percentagemultiplier = 1 + (growthrate/100)

    while population < targetpopulation:

        population = population * percentagemultiplier
        population = population + netmigration

        years += 1

    return years

    

print(get_years_of_growth(1000, 2000, 2 ,12))