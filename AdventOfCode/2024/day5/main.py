def find_middle_sum(good_pages_nums:list[list[int]])->int:
    out = 0
    for pages_nums in good_pages_nums:
        l = len(pages_nums)
        mid = (l + 1)/2
        mid_index = int(mid) - 1
        out += pages_nums[mid_index]
    return out

    

def get_ordering_error_nums(page_nums:list[int],rules:dict)->(list,int):
    good_page_nums = True
    error_count = 0
    errors = []
    for key_val in rules.keys():
        if key_val in page_nums:
            for page_num in page_nums:
                if page_num in rules[key_val]:
                    key_val_pos = page_nums.index(key_val)
                    page_num_pos = page_nums.index(page_num)
                    if page_num_pos < key_val_pos:
                        error_count += 1
                        errors.append((key_val,page_num))
    return errors,error_count


def swap(source:list,index1:int,index2:int)->list:
    swap_list = source.copy()
    t = swap_list[index2]
    swap_list[index2] = swap_list[index1]
    swap_list[index1] = t
    return swap_list

def fix_pages_order(bad_pages_nums:list[list[int]],rules:dict):
    for bad_page_nums in bad_pages_nums:
        print(bad_page_nums)
        errors,error_count = get_ordering_error_nums(bad_page_nums,rules)
        while error_count:
            for error in errors:
                print(error)
                print(bad_page_nums)
                index1 = bad_page_nums.index(error[0])
                index2 = bad_page_nums.index(error[1])
                bad_page_nums = swap(bad_pages_nums,index1,index2)
                _,error_count = get_ordering_error_nums(bad_page_nums,rules)



def check_rules(pages_nums:list[list[int]],rules:dict)->list[list[int]]:
    '''Does the rule checking'''
    bad_pages_nums = []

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
        if not good_page_nums:
            bad_pages_nums.append(page_nums)

    return bad_pages_nums
sorted
                            
                            
        
        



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
    bad_pages_nums = check_rules(pages_nums,rules)
    fix_pages_order(bad_pages_nums,rules)
            
