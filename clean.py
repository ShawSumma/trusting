import sys

class Cell:
    def __init__(self, car, cdr):
        self.car = car
        self.cdr = cdr

def cons_(car, cdr):
    return Cell(car, cdr)

def car_(cell):
    return cell.car

def cdr_(cell):
    return cell.cdr

def puts_(text):
    out = []
    while text != 0:
        out.append(chr(text.car))
        text = text.cdr
    print(''.join(out))
    return 0

def linked(values):
    out = 0
    for value in reversed(values):
        out = Cell(value, out)
    return out

def string(value):
    return linked(list(map(ord, value)))

def index(cells, count):
    for step in range(count):
        cells = cells.cdr
    return cells.car

def reverse_onto_(items_, tail_):
    out_ = tail_
    rest_ = items_
    while int(rest_ != linked([])) != 0:
        out_ = cons_(car_(rest_), out_)
        rest_ = cdr_(rest_)
    return out_
    return 0

def reverse_(items_):
    return reverse_onto_(items_, linked([]))
    return 0

def append_(left_, right_):
    return reverse_onto_(reverse_(left_), right_)
    return 0

def join_(texts_):
    out_ = linked([])
    rest_ = reverse_(texts_)
    while int(rest_ != linked([])) != 0:
        out_ = append_(car_(rest_), out_)
        rest_ = cdr_(rest_)
    return out_
    return 0

def separated_(texts_):
    out_ = linked([])
    rest_ = reverse_(texts_)
    while int(rest_ != linked([])) != 0:
        if int(out_ == linked([])) != 0:
            out_ = car_(rest_)
        else:
            out_ = join_(linked([car_(rest_), string(", "), out_]))
        rest_ = cdr_(rest_)
    return out_
    return 0

def length_(items_):
    count_ = 0
    rest_ = items_
    while int(rest_ != linked([])) != 0:
        count_ = (count_ + 1)
        rest_ = cdr_(rest_)
    return count_
    return 0

def equal_(left_, right_):
    a_ = left_
    b_ = right_
    while int(int(int(a_ != linked([])) != 0 and int(b_ != linked([])) != 0) != 0 and int(car_(a_) == car_(b_)) != 0) != 0:
        a_ = cdr_(a_)
        b_ = cdr_(b_)
    return int(int(a_ == linked([])) != 0 and int(b_ == linked([])) != 0)
    return 0

def contains_(items_, item_):
    rest_ = items_
    while int(int(rest_ != linked([])) != 0 and int(car_(rest_) != item_) != 0) != 0:
        rest_ = cdr_(rest_)
    return int(rest_ != linked([]))
    return 0

def contains_text_(texts_, text_):
    rest_ = texts_
    while int(int(rest_ != linked([])) != 0 and int(equal_(car_(rest_), text_) == 0) != 0) != 0:
        rest_ = cdr_(rest_)
    return int(rest_ != linked([]))
    return 0

def drop_(items_, count_):
    rest_ = items_
    left_ = count_
    while int(int(rest_ != linked([])) != 0 and int(left_ > 0) != 0) != 0:
        rest_ = cdr_(rest_)
        left_ = (left_ - 1)
    return rest_
    return 0

def char_at_(source_, count_):
    rest_ = drop_(source_, count_)
    if int(rest_ == linked([])) != 0:
        return 0
    else:
        return car_(rest_)
    return 0

def between_(items_, end_):
    out_ = linked([])
    rest_ = items_
    while int(rest_ != end_) != 0:
        out_ = cons_(car_(rest_), out_)
        rest_ = cdr_(rest_)
    return reverse_(out_)
    return 0

def digits_(value_):
    out_ = linked([])
    rest_ = value_
    while int(rest_ > 9) != 0:
        out_ = cons_((48 + (rest_ % 10)), out_)
        rest_ = (rest_ // 10)
    return cons_((48 + rest_), out_)
    return 0

def letter_(char_):
    return int(int(int(int(char_ >= 97) != 0 and int(char_ <= 122) != 0) != 0 or int(int(char_ >= 65) != 0 and int(char_ <= 90) != 0) != 0) != 0 or int(char_ == 95) != 0)
    return 0

def digit_(char_):
    return int(int(char_ >= 48) != 0 and int(char_ <= 57) != 0)
    return 0

def number_(text_):
    value_ = 0
    rest_ = text_
    while int(rest_ != linked([])) != 0:
        value_ = (((value_ * 10) + car_(rest_)) - 48)
        rest_ = cdr_(rest_)
    return value_
    return 0

def escape_(char_):
    if int(char_ == 110) != 0:
        return 10
    else:
        if int(char_ == 116) != 0:
            return 9
        else:
            if int(char_ == 114) != 0:
                return 13
            else:
                if int(int(int(char_ == 92) != 0 or int(char_ == 39) != 0) != 0 or int(char_ == 34) != 0) != 0:
                    return char_
                else:
                    return (-1)
    return 0

def word_end_(source_):
    rest_ = source_
    while int(int(rest_ != linked([])) != 0 and int(letter_(car_(rest_)) != 0 or digit_(car_(rest_)) != 0) != 0) != 0:
        rest_ = cdr_(rest_)
    return rest_
    return 0

def number_end_(source_):
    rest_ = source_
    while int(int(rest_ != linked([])) != 0 and digit_(car_(rest_)) != 0) != 0:
        rest_ = cdr_(rest_)
    return rest_
    return 0

def line_end_(source_):
    rest_ = source_
    while int(int(rest_ != linked([])) != 0 and int(car_(rest_) != 10) != 0) != 0:
        rest_ = cdr_(rest_)
    return rest_
    return 0

def lines_between_(source_, end_):
    count_ = 0
    rest_ = source_
    while int(rest_ != end_) != 0:
        if int(car_(rest_) == 10) != 0:
            count_ = (count_ + 1)
        else:
            pass
        rest_ = cdr_(rest_)
    return count_
    return 0

def scan_string_(source_, line_):
    out_ = linked([])
    rest_ = cdr_(source_)
    while int(int(rest_ != linked([])) != 0 and int(car_(rest_) != 34) != 0) != 0:
        if int(car_(rest_) != 92) != 0:
            out_ = cons_(car_(rest_), out_)
            rest_ = cdr_(rest_)
        else:
            if int(escape_(char_at_(rest_, 1)) != (-1)) != 0:
                out_ = cons_(escape_(char_at_(rest_, 1)), out_)
                rest_ = drop_(rest_, 2)
            else:
                return cons_(linked([5, string("a bad escape"), line_]), linked([]))
    if int(rest_ == linked([])) != 0:
        return cons_(linked([5, string("an unclosed string"), line_]), linked([]))
    else:
        return cons_(linked([3, reverse_(out_), line_]), cdr_(rest_))
    return 0

def close_character_(char_, rest_, line_):
    if int(int(char_ == (-1)) != 0 or int(char_at_(rest_, 0) != 39) != 0) != 0:
        return cons_(linked([5, string("a bad character"), line_]), linked([]))
    else:
        return cons_(linked([2, digits_(char_), line_]), cdr_(rest_))
    return 0

def scan_character_(source_, line_):
    if int(char_at_(source_, 1) == 92) != 0:
        return close_character_(escape_(char_at_(source_, 2)), drop_(source_, 3), line_)
    else:
        return close_character_(char_at_(source_, 1), drop_(source_, 2), line_)
    return 0

def scan_symbol_(source_, line_):
    if int(contains_(string("=!<>"), car_(source_)) != 0 and int(char_at_(source_, 1) == 61) != 0) != 0:
        return cons_(linked([4, linked([car_(source_), 61]), line_]), drop_(source_, 2))
    else:
        return cons_(linked([4, linked([car_(source_)]), line_]), cdr_(source_))
    return 0

def scan_(source_, line_):
    char_ = car_(source_)
    if letter_(char_) != 0:
        end_ = word_end_(source_)
        return cons_(linked([1, between_(source_, end_), line_]), end_)
    else:
        if digit_(char_) != 0:
            end_ = number_end_(source_)
            return cons_(linked([2, digits_(number_(between_(source_, end_))), line_]), end_)
        else:
            if int(char_ == 34) != 0:
                return scan_string_(source_, line_)
            else:
                if int(char_ == 39) != 0:
                    return scan_character_(source_, line_)
                else:
                    return scan_symbol_(source_, line_)
    return 0

def lex_(source_):
    tokens_ = linked([])
    rest_ = source_
    line_ = 1
    while int(rest_ != linked([])) != 0:
        if contains_(string(" \t\r\n"), car_(rest_)) != 0:
            line_ = (line_ + int(car_(rest_) == 10))
            rest_ = cdr_(rest_)
        else:
            if int(car_(rest_) == 35) != 0:
                rest_ = line_end_(rest_)
            else:
                scanned_ = scan_(rest_, line_)
                tokens_ = cons_(car_(scanned_), tokens_)
                line_ = (line_ + lines_between_(rest_, cdr_(scanned_)))
                rest_ = cdr_(scanned_)
    return reverse_(cons_(linked([6, string("the end"), line_]), tokens_))
    return 0

def kind_of_(token_):
    return index(token_, 0)
    return 0

def text_of_(token_):
    return index(token_, 1)
    return 0

def line_of_(token_):
    return index(token_, 2)
    return 0

def ended_(tokens_):
    return int(int(kind_of_(car_(tokens_)) == 6) != 0 or int(kind_of_(car_(tokens_)) == 7) != 0)
    return 0

def next_is_(tokens_, text_):
    kind_ = kind_of_(car_(tokens_))
    return int(int(int(kind_ == 1) != 0 or int(kind_ == 4) != 0) != 0 and equal_(text_of_(car_(tokens_)), text_) != 0)
    return 0

def next_is_name_(tokens_):
    words_ = linked([string("const"), string("def"), string("if"), string("elif"), string("else"), string("while"), string("return"), string("and"), string("or"), string("not")])
    return int(int(kind_of_(car_(tokens_)) == 1) != 0 and int(contains_text_(words_, text_of_(car_(tokens_))) == 0) != 0)
    return 0

def report_(tokens_, wanted_):
    token_ = car_(tokens_)
    if int(kind_of_(token_) == 7) != 0:
        return tokens_
    else:
        return linked([linked([7, join_(linked([string("line "), digits_(line_of_(token_)), string(": expected "), wanted_, string(" but found "), text_of_(token_)]))])])
    return 0

def expect_(tokens_, text_):
    if next_is_(tokens_, text_) != 0:
        return cdr_(tokens_)
    else:
        return report_(tokens_, text_)
    return 0

def parse_name_(tokens_):
    if next_is_name_(tokens_) != 0:
        return tokens_
    else:
        return cons_(car_(tokens_), report_(tokens_, string("a name")))
    return 0

def parse_program_(tokens_):
    constants_ = linked([])
    functions_ = linked([])
    rest_ = tokens_
    while int(ended_(rest_) == 0) != 0:
        if next_is_(rest_, string("const")) != 0:
            constant_ = parse_constant_(cdr_(rest_))
            constants_ = cons_(car_(constant_), constants_)
            rest_ = cdr_(constant_)
        else:
            function_ = parse_function_(rest_)
            functions_ = cons_(car_(function_), functions_)
            rest_ = cdr_(function_)
    return cons_(linked([reverse_(constants_), reverse_(functions_)]), rest_)
    return 0

def parse_constant_(tokens_):
    name_ = parse_name_(tokens_)
    rest_ = expect_(cdr_(name_), string("="))
    if next_is_(rest_, string("-")) != 0:
        value_ = parse_number_(cdr_(rest_))
        return cons_(linked([car_(name_), linked([6, car_(value_)])]), cdr_(value_))
    else:
        value_ = parse_number_(rest_)
        return cons_(linked([car_(name_), car_(value_)]), cdr_(value_))
    return 0

def parse_number_(tokens_):
    node_ = linked([1, text_of_(car_(tokens_))])
    if int(kind_of_(car_(tokens_)) == 2) != 0:
        return cons_(node_, cdr_(tokens_))
    else:
        return cons_(node_, report_(tokens_, string("a number")))
    return 0

def parse_function_(tokens_):
    name_ = parse_name_(expect_(tokens_, string("def")))
    params_ = parse_params_(expect_(cdr_(name_), string("(")))
    body_ = parse_block_(cdr_(params_))
    return cons_(linked([car_(name_), car_(params_), car_(body_)]), cdr_(body_))
    return 0

def parse_params_(tokens_):
    out_ = linked([])
    rest_ = tokens_
    while int(int(next_is_(rest_, string(")")) == 0) != 0 and int(ended_(rest_) == 0) != 0) != 0:
        name_ = parse_name_(rest_)
        out_ = cons_(car_(name_), out_)
        rest_ = cdr_(name_)
        if int(next_is_(rest_, string(")")) == 0) != 0:
            rest_ = expect_(rest_, string(","))
        else:
            pass
    return cons_(reverse_(out_), expect_(rest_, string(")")))
    return 0

def parse_block_(tokens_):
    out_ = linked([])
    rest_ = expect_(tokens_, string("{"))
    while int(int(next_is_(rest_, string("}")) == 0) != 0 and int(ended_(rest_) == 0) != 0) != 0:
        statement_ = parse_statement_(rest_)
        out_ = cons_(car_(statement_), out_)
        rest_ = cdr_(statement_)
    return cons_(reverse_(out_), expect_(rest_, string("}")))
    return 0

def parse_statement_(tokens_):
    if next_is_(tokens_, string("return")) != 0:
        value_ = parse_expression_(cdr_(tokens_))
        return cons_(linked([10, car_(value_)]), cdr_(value_))
    else:
        if next_is_(tokens_, string("while")) != 0:
            condition_ = parse_expression_(cdr_(tokens_))
            body_ = parse_block_(cdr_(condition_))
            return cons_(linked([11, car_(condition_), car_(body_)]), cdr_(body_))
        else:
            if next_is_(tokens_, string("if")) != 0:
                return parse_branch_(tokens_)
            else:
                name_ = parse_name_(tokens_)
                if next_is_(cdr_(name_), string("=")) != 0:
                    value_ = parse_expression_(cdr_(cdr_(name_)))
                    return cons_(linked([9, car_(name_), car_(value_)]), cdr_(value_))
                else:
                    arguments_ = parse_items_(expect_(cdr_(name_), string("(")), string(")"))
                    return cons_(linked([3, car_(name_), car_(arguments_)]), cdr_(arguments_))
    return 0

def parse_branch_(tokens_):
    condition_ = parse_expression_(cdr_(tokens_))
    body_ = parse_block_(cdr_(condition_))
    rest_ = cdr_(body_)
    if next_is_(rest_, string("elif")) != 0:
        other_ = parse_branch_(rest_)
        return cons_(linked([12, car_(condition_), car_(body_), linked([car_(other_)])]), cdr_(other_))
    else:
        if next_is_(rest_, string("else")) != 0:
            other_ = parse_block_(cdr_(rest_))
            return cons_(linked([12, car_(condition_), car_(body_), car_(other_)]), cdr_(other_))
        else:
            return cons_(linked([12, car_(condition_), car_(body_), linked([])]), rest_)
    return 0

def parse_items_(tokens_, close_):
    out_ = linked([])
    rest_ = tokens_
    while int(int(next_is_(rest_, close_) == 0) != 0 and int(ended_(rest_) == 0) != 0) != 0:
        value_ = parse_expression_(rest_)
        out_ = cons_(car_(value_), out_)
        rest_ = cdr_(value_)
        if int(next_is_(rest_, close_) == 0) != 0:
            rest_ = expect_(rest_, string(","))
        else:
            pass
    return cons_(reverse_(out_), expect_(rest_, close_))
    return 0

def level_(token_):
    if int(int(kind_of_(token_) != 1) != 0 and int(kind_of_(token_) != 4) != 0) != 0:
        return 0
    else:
        if equal_(text_of_(token_), string("or")) != 0:
            return 1
        else:
            if equal_(text_of_(token_), string("and")) != 0:
                return 2
            else:
                if contains_text_(linked([string("=="), string("!="), string("<"), string(">"), string("<="), string(">=")]), text_of_(token_)) != 0:
                    return 3
                else:
                    if contains_text_(linked([string("+"), string("-")]), text_of_(token_)) != 0:
                        return 4
                    else:
                        if contains_text_(linked([string("*"), string("/"), string("%")]), text_of_(token_)) != 0:
                            return 5
                        else:
                            return 0
    return 0

def parse_expression_(tokens_):
    return parse_binary_(tokens_, 1)
    return 0

def parse_binary_(tokens_, least_):
    left_ = parse_prefix_(tokens_)
    while int(level_(car_(cdr_(left_))) >= least_) != 0:
        operator_ = car_(cdr_(left_))
        right_ = parse_binary_(cdr_(cdr_(left_)), (level_(operator_) + 1))
        left_ = cons_(linked([8, text_of_(operator_), car_(left_), car_(right_)]), cdr_(right_))
    return left_
    return 0

def parse_prefix_(tokens_):
    if next_is_(tokens_, string("not")) != 0:
        value_ = parse_binary_(cdr_(tokens_), 3)
        return cons_(linked([7, car_(value_)]), cdr_(value_))
    else:
        if next_is_(tokens_, string("-")) != 0:
            value_ = parse_prefix_(cdr_(tokens_))
            return cons_(linked([6, car_(value_)]), cdr_(value_))
        else:
            return parse_indexed_(tokens_)
    return 0

def parse_indexed_(tokens_):
    out_ = parse_primary_(tokens_)
    while next_is_(cdr_(out_), string("[")) != 0:
        count_ = parse_expression_(cdr_(cdr_(out_)))
        out_ = cons_(linked([5, car_(out_), car_(count_)]), expect_(cdr_(count_), string("]")))
    return out_
    return 0

def parse_primary_(tokens_):
    token_ = car_(tokens_)
    if int(kind_of_(token_) == 2) != 0:
        return parse_number_(tokens_)
    else:
        if int(kind_of_(token_) == 3) != 0:
            return cons_(linked([13, text_of_(token_)]), cdr_(tokens_))
        else:
            if next_is_(tokens_, string("(")) != 0:
                inner_ = parse_expression_(cdr_(tokens_))
                return cons_(car_(inner_), expect_(cdr_(inner_), string(")")))
            else:
                if next_is_(tokens_, string("[")) != 0:
                    items_ = parse_items_(cdr_(tokens_), string("]"))
                    return cons_(linked([4, car_(items_)]), cdr_(items_))
                else:
                    if next_is_name_(tokens_) != 0:
                        if next_is_(cdr_(tokens_), string("(")) != 0:
                            arguments_ = parse_items_(cdr_(cdr_(tokens_)), string(")"))
                            return cons_(linked([3, token_, car_(arguments_)]), cdr_(arguments_))
                        else:
                            return cons_(linked([2, token_]), cdr_(tokens_))
                    else:
                        return cons_(linked([2, token_]), report_(tokens_, string("an expression")))
    return 0

def find_(entries_, text_):
    rest_ = entries_
    while int(int(rest_ != linked([])) != 0 and int(equal_(car_(car_(rest_)), text_) == 0) != 0) != 0:
        rest_ = cdr_(rest_)
    if int(rest_ == linked([])) != 0:
        return linked([])
    else:
        return car_(rest_)
    return 0

def constant_of_(known_, name_):
    return find_(index(known_, 0), text_of_(name_))
    return 0

def arity_of_(known_, name_):
    return find_(index(known_, 1), text_of_(name_))
    return 0

def complaint_(name_, message_):
    return join_(linked([string("line "), digits_(line_of_(name_)), string(": "), text_of_(name_), string(" "), message_]))
    return 0

def define_(name_, known_):
    if int(int(constant_of_(known_, name_) != linked([])) != 0 or int(arity_of_(known_, name_) != linked([])) != 0) != 0:
        return complaint_(name_, string("is already defined"))
    else:
        return linked([])
    return 0

def know_constants_(constants_, before_):
    known_ = before_
    rest_ = constants_
    while int(rest_ != linked([])) != 0:
        name_ = index(car_(rest_), 0)
        clash_ = define_(name_, known_)
        if int(clash_ != linked([])) != 0:
            return cons_(clash_, known_)
        else:
            known_ = linked([cons_(cons_(text_of_(name_), index(car_(rest_), 1)), index(known_, 0)), index(known_, 1)])
        rest_ = cdr_(rest_)
    return cons_(linked([]), known_)
    return 0

def know_functions_(functions_, before_):
    known_ = before_
    rest_ = functions_
    while int(rest_ != linked([])) != 0:
        name_ = index(car_(rest_), 0)
        clash_ = define_(name_, known_)
        if int(clash_ != linked([])) != 0:
            return cons_(clash_, known_)
        else:
            known_ = linked([index(known_, 0), cons_(cons_(text_of_(name_), length_(index(car_(rest_), 1))), index(known_, 1))])
        rest_ = cdr_(rest_)
    return cons_(linked([]), known_)
    return 0

def know_(program_):
    builtins_ = linked([cons_(string("cons"), 2), cons_(string("car"), 1), cons_(string("cdr"), 1), cons_(string("puts"), 1)])
    constants_ = know_constants_(index(program_, 0), linked([linked([]), builtins_]))
    if int(car_(constants_) != linked([])) != 0:
        return constants_
    else:
        return know_functions_(index(program_, 1), cdr_(constants_))
    return 0

def check_program_(program_, known_):
    rest_ = index(program_, 1)
    while int(rest_ != linked([])) != 0:
        problem_ = check_function_(car_(rest_), known_)
        if int(problem_ != linked([])) != 0:
            return problem_
        else:
            pass
        rest_ = cdr_(rest_)
    start_ = find_(index(known_, 1), string("main"))
    if int(int(start_ != linked([])) != 0 and int(cdr_(start_) == 1) != 0) != 0:
        return linked([])
    else:
        return string("expected def main with one parameter")
    return 0

def check_function_(function_, known_):
    names_ = linked([])
    rest_ = index(function_, 1)
    while int(rest_ != linked([])) != 0:
        param_ = car_(rest_)
        clash_ = define_(param_, known_)
        if int(clash_ != linked([])) != 0:
            return clash_
        else:
            if contains_text_(names_, text_of_(param_)) != 0:
                return complaint_(param_, string("is already defined"))
            else:
                names_ = cons_(text_of_(param_), names_)
        rest_ = cdr_(rest_)
    return check_block_(index(function_, 2), names_, 1, known_)
    return 0

def check_block_(block_, outer_, place_, known_):
    names_ = outer_
    rest_ = block_
    while int(rest_ != linked([])) != 0:
        statement_ = car_(rest_)
        problem_ = check_statement_(statement_, names_, place_, known_)
        if int(problem_ != linked([])) != 0:
            return problem_
        else:
            if int(index(statement_, 0) == 9) != 0:
                names_ = cons_(text_of_(index(statement_, 1)), names_)
            else:
                pass
        rest_ = cdr_(rest_)
    return linked([])
    return 0

def check_statement_(statement_, names_, place_, known_):
    kind_ = index(statement_, 0)
    if int(kind_ == 9) != 0:
        problem_ = check_expression_(index(statement_, 2), names_, known_)
        if int(problem_ != linked([])) != 0:
            return problem_
        else:
            if int(contains_text_(names_, text_of_(index(statement_, 1))) != 0 and int(place_ == 1) != 0) != 0:
                return complaint_(index(statement_, 1), string("is assigned again outside a loop"))
            else:
                return define_(index(statement_, 1), known_)
    else:
        if int(kind_ == 10) != 0:
            return check_expression_(index(statement_, 1), names_, known_)
        else:
            if int(kind_ == 11) != 0:
                problem_ = check_expression_(index(statement_, 1), names_, known_)
                if int(problem_ != linked([])) != 0:
                    return problem_
                else:
                    return check_block_(index(statement_, 2), names_, 2, known_)
            else:
                if int(kind_ == 12) != 0:
                    first_ = check_expression_(index(statement_, 1), names_, known_)
                    second_ = check_block_(index(statement_, 2), names_, place_, known_)
                    if int(first_ != linked([])) != 0:
                        return first_
                    else:
                        if int(second_ != linked([])) != 0:
                            return second_
                        else:
                            return check_block_(index(statement_, 3), names_, place_, known_)
                else:
                    return check_expression_(statement_, names_, known_)
    return 0

def check_expression_(node_, names_, known_):
    kind_ = index(node_, 0)
    if int(int(kind_ == 1) != 0 or int(kind_ == 13) != 0) != 0:
        return linked([])
    else:
        if int(kind_ == 2) != 0:
            if int(contains_text_(names_, text_of_(index(node_, 1))) != 0 or int(constant_of_(known_, index(node_, 1)) != linked([])) != 0) != 0:
                return linked([])
            else:
                return complaint_(index(node_, 1), string("is not defined"))
        else:
            if int(kind_ == 3) != 0:
                arity_ = arity_of_(known_, index(node_, 1))
                if int(arity_ == linked([])) != 0:
                    return complaint_(index(node_, 1), string("is not a function"))
                else:
                    if int(cdr_(arity_) != length_(index(node_, 2))) != 0:
                        return complaint_(index(node_, 1), string("has the wrong number of arguments"))
                    else:
                        return check_all_(index(node_, 2), names_, known_)
            else:
                if int(kind_ == 4) != 0:
                    return check_all_(index(node_, 1), names_, known_)
                else:
                    if int(kind_ == 8) != 0:
                        return check_all_(linked([index(node_, 2), index(node_, 3)]), names_, known_)
                    else:
                        return check_all_(cdr_(node_), names_, known_)
    return 0

def check_all_(nodes_, names_, known_):
    rest_ = nodes_
    while int(rest_ != linked([])) != 0:
        problem_ = check_expression_(car_(rest_), names_, known_)
        if int(problem_ != linked([])) != 0:
            return problem_
        else:
            pass
        rest_ = cdr_(rest_)
    return linked([])
    return 0

def prelude_():
    return string("import sys\n\nclass Cell:\n    def __init__(self, car, cdr):\n        self.car = car\n        self.cdr = cdr\n\ndef cons_(car, cdr):\n    return Cell(car, cdr)\n\ndef car_(cell):\n    return cell.car\n\ndef cdr_(cell):\n    return cell.cdr\n\ndef puts_(text):\n    out = []\n    while text != 0:\n        out.append(chr(text.car))\n        text = text.cdr\n    print(''.join(out))\n    return 0\n\ndef linked(values):\n    out = 0\n    for value in reversed(values):\n        out = Cell(value, out)\n    return out\n\ndef string(value):\n    return linked(list(map(ord, value)))\n\ndef index(cells, count):\n    for step in range(count):\n        cells = cells.cdr\n    return cells.car\n\n")
    return 0

def emit_program_(program_, known_):
    out_ = linked([prelude_()])
    rest_ = index(program_, 1)
    while int(rest_ != linked([])) != 0:
        out_ = cons_(emit_function_(car_(rest_), known_), out_)
        rest_ = cdr_(rest_)
    return join_(reverse_(cons_(string("sys.exit(main_(linked(list(map(string, sys.argv[1:])))))"), out_)))
    return 0

def emit_function_(function_, known_):
    params_ = linked([])
    rest_ = reverse_(index(function_, 1))
    while int(rest_ != linked([])) != 0:
        params_ = cons_(emit_name_(car_(rest_)), params_)
        rest_ = cdr_(rest_)
    return join_(linked([string("def "), emit_name_(index(function_, 0)), string("("), separated_(params_), string("):\n"), emit_block_(index(function_, 2), string("    "), known_), string("    return 0\n\n")]))
    return 0

def emit_name_(name_):
    return append_(text_of_(name_), string("_"))
    return 0

def emit_block_(block_, indent_, known_):
    if int(block_ == linked([])) != 0:
        return append_(indent_, string("pass\n"))
    else:
        out_ = linked([])
        rest_ = block_
        while int(rest_ != linked([])) != 0:
            out_ = cons_(append_(indent_, emit_statement_(car_(rest_), indent_, known_)), out_)
            rest_ = cdr_(rest_)
        return join_(reverse_(out_))
    return 0

def emit_statement_(statement_, indent_, known_):
    inner_ = append_(indent_, string("    "))
    kind_ = index(statement_, 0)
    if int(kind_ == 9) != 0:
        return join_(linked([emit_name_(index(statement_, 1)), string(" = "), emit_(index(statement_, 2), known_), string("\n")]))
    else:
        if int(kind_ == 10) != 0:
            return join_(linked([string("return "), emit_(index(statement_, 1), known_), string("\n")]))
        else:
            if int(kind_ == 11) != 0:
                return join_(linked([string("while "), emit_(index(statement_, 1), known_), string(" != 0:\n"), emit_block_(index(statement_, 2), inner_, known_)]))
            else:
                if int(kind_ == 12) != 0:
                    yes_ = join_(linked([string("if "), emit_(index(statement_, 1), known_), string(" != 0:\n"), emit_block_(index(statement_, 2), inner_, known_)]))
                    return join_(linked([yes_, indent_, string("else:\n"), emit_block_(index(statement_, 3), inner_, known_)]))
                else:
                    return append_(emit_(statement_, known_), string("\n"))
    return 0

def emit_(node_, known_):
    kind_ = index(node_, 0)
    if int(kind_ == 1) != 0:
        return index(node_, 1)
    else:
        if int(kind_ == 13) != 0:
            return join_(linked([string("string(\""), quoted_(index(node_, 1)), string("\")")]))
        else:
            if int(kind_ == 2) != 0:
                constant_ = constant_of_(known_, index(node_, 1))
                if int(constant_ == linked([])) != 0:
                    return emit_name_(index(node_, 1))
                else:
                    return emit_(cdr_(constant_), known_)
            else:
                if int(kind_ == 3) != 0:
                    return join_(linked([emit_name_(index(node_, 1)), string("("), emit_all_(index(node_, 2), known_), string(")")]))
                else:
                    if int(kind_ == 4) != 0:
                        return join_(linked([string("linked(["), emit_all_(index(node_, 1), known_), string("])")]))
                    else:
                        if int(kind_ == 5) != 0:
                            return join_(linked([string("index("), emit_(index(node_, 1), known_), string(", "), emit_(index(node_, 2), known_), string(")")]))
                        else:
                            if int(kind_ == 6) != 0:
                                return join_(linked([string("(-"), emit_(index(node_, 1), known_), string(")")]))
                            else:
                                if int(kind_ == 7) != 0:
                                    return join_(linked([string("int("), emit_(index(node_, 1), known_), string(" == 0)")]))
                                else:
                                    return emit_binary_(index(node_, 1), emit_(index(node_, 2), known_), emit_(index(node_, 3), known_))
    return 0

def emit_binary_(operator_, left_, right_):
    if contains_text_(linked([string("or"), string("and")]), operator_) != 0:
        return join_(linked([string("int("), left_, string(" != 0 "), operator_, string(" "), right_, string(" != 0)")]))
    else:
        if equal_(operator_, string("/")) != 0:
            return join_(linked([string("("), left_, string(" // "), right_, string(")")]))
        else:
            if contains_text_(linked([string("+"), string("-"), string("*"), string("%")]), operator_) != 0:
                return join_(linked([string("("), left_, string(" "), operator_, string(" "), right_, string(")")]))
            else:
                return join_(linked([string("int("), left_, string(" "), operator_, string(" "), right_, string(")")]))
    return 0

def quote_(char_):
    if int(char_ == 10) != 0:
        return string("\\n")
    else:
        if int(char_ == 9) != 0:
            return string("\\t")
        else:
            if int(char_ == 13) != 0:
                return string("\\r")
            else:
                if int(int(char_ == 92) != 0 or int(char_ == 34) != 0) != 0:
                    return linked([92, char_])
                else:
                    return linked([char_])
    return 0

def quoted_(text_):
    out_ = linked([])
    rest_ = reverse_(text_)
    while int(rest_ != linked([])) != 0:
        out_ = append_(quote_(car_(rest_)), out_)
        rest_ = cdr_(rest_)
    return out_
    return 0

def emit_all_(nodes_, known_):
    out_ = linked([])
    rest_ = nodes_
    while int(rest_ != linked([])) != 0:
        out_ = cons_(emit_(car_(rest_), known_), out_)
        rest_ = cdr_(rest_)
    return separated_(reverse_(out_))
    return 0

def compile_(source_):
    parsed_ = parse_program_(lex_(source_))
    if int(kind_of_(car_(cdr_(parsed_))) == 7) != 0:
        puts_(text_of_(car_(cdr_(parsed_))))
        return 1
    else:
        known_ = know_(car_(parsed_))
        problem_ = check_known_(car_(parsed_), known_)
        if int(problem_ != linked([])) != 0:
            puts_(problem_)
            return 1
        else:
            puts_(emit_program_(car_(parsed_), cdr_(known_)))
            return 0
    return 0

def check_known_(program_, known_):
    if int(car_(known_) != linked([])) != 0:
        return car_(known_)
    else:
        return check_program_(program_, cdr_(known_))
    return 0

def main_(args_):
    return compile_(index(args_, 0))
    return 0

sys.exit(main_(linked(list(map(string, sys.argv[1:])))))
