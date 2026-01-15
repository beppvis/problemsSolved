

def find_middle_sum(good_pages_nums:list[list[int]])->int:
    out = 0
    for pages_nums in good_pages_nums:
        l = len(pages_nums)
        mid = (l + 1)/2
        mid_index = int(mid) - 1
        out += pages_nums[mid_index]
    return out

    


def check_rules(pages_nums:list[list[int]],rules:dict):
    '''Does the rule checking'''
    good_pages_nums = []

    for page_nums in pages_nums:
        good_page_nums = True
        for key_val in rules.keys():
            if key_val in page_nums:
                for page_num in page_nums:
                    if page_num in rules[key_val]:
                        key_val_pos = page_nums.index(key_val)
                        page_num_pos = page_nums.index(page_num)
                        if page_num_pos < key_val_pos:
                            good_page_nums = False
        if good_page_nums:
            good_pages_nums.append(page_nums)

    return good_pages_nums

                            
                            
        
        



def parsing(lines:list[str]) -> (dict,list):
    rules = {}
    pages_nums = []
    for line in lines:
        line = line.strip()
        if len(line.split("|")) > 1:
            numbers = list(map(int,line.split("|"))) 
            if numbers[0] not in rules : rules[numbers[0]] = [numbers[1]]
            else: rules[numbers[0]].append(numbers[1])
        elif len(line.split(",")) > 1:
            numbers =list(map(int,line.split(","))) 
            pages_nums.append(numbers)
    return rules,pages_nums

            
            
    


with open("in.txt") as f:
    lines = f.readlines()    
    rules,pages_nums = parsing(lines)
    good_pages_nums = check_rules(pages_nums,rules)
    out = find_middle_sum(good_pages_nums) 
    print(out)
    
