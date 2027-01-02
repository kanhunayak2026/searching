def shiping(weights,days):
    for capacity in range(max(weights),sum(weights)+1):
        required_day=1
        current_weight=0
        for weight in weights:
            if current_weight+weight >capacity:
                required_day+=1
                current_weight=0
            current_weight+=weight
        if required_day<=days:
            return capacity

weights=[2,3,4]
days=2
print(shiping(weights,days))

