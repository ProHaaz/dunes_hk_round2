

from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.utils import timezone

from . import q_ans
from .models import Contestant, UserCode
import problems_list.models as pbl_m

import traceback
from io import StringIO
from contextlib import redirect_stdout  # Add this import
import time




global no_of_q
no_of_q = 10


def execute_code(code):
    if "input" in code:
        return 0,0

    try:
        # Capture standard output in a buffer
        output_buffer = StringIO()
        tm = 0
        for i in range(10):
            start = time.perf_counter_ns()
            exec(code,{})
            end = time.perf_counter_ns()
            tm += end-start
        tm = tm/10
        with redirect_stdout(output_buffer):
            exec(code,{})
        output = output_buffer.getvalue()
    except Exception as e:
        # Provide detailed error information
        output = f"Error: {str(e)}\n{traceback.format_exc()}"
    return [output + f'''
Run Time: {tm*1e-6} ms''',output]


def index(request,q_no):

    if not request.user.is_authenticated:
        return redirect('/')
    event = pbl_m.Event.objects.first()
    if not event.start:
        return redirect('/')

    current_user = Contestant.objects.get(pk=request.user.id)

    try:
        code = UserCode.objects.get(user=current_user,qn_no=q_no)
        data = {'code': code.code,
                'h_d':eval('q_ans.q'+str(q_no)),
                'q_no':q_no,
                'no_of_q':no_of_q,
                "prev_q":q_no-1,
                "next_q":q_no+1}
    except:
        coderead = ''
        if request.method == "POST":
            coderead = request.POST['codearea']
        print(request.method)
        data = {'h_d': eval('q_ans.q' + str(q_no)),
                'code': coderead,
                'q_no': q_no,
                'no_of_q': no_of_q,
                "prev_q": q_no - 1,
                "next_q": q_no + 1}

    return render(request, 'problem.html', context=data)


def remove(string):
    string = str(string)
    ns = ""
    for i in string:
        if not i.isspace():
            ns += i
    return ns


def score_inc():
    event = pbl_m.Event.objects.first()
    time = (event.event_date - timezone.now()).seconds
    if time > 3600:
        return 0
    no_times = (3600-time)//120
    si = 150 - (no_times*3)
    return si


def submit(request, q_no):

    if not request.user.is_authenticated:
        return redirect('/')
    event = pbl_m.Event.objects.first()
    if not event.start:
        return redirect('/')

    user = Contestant.objects.get(pk=request.user.id)
    score_increment = score_inc()
    print(score_increment)

    if q_no == 1:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user,qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_1)):
                coderead_upd = f'''
nums = {q_ans.tc_1[i]}
''' + coderead
                output = execute_code(coderead_upd)[1]

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})

                if output == q_ans.ans_1[i]:
                    print(output)
                    pass
                else:
                    print('incorrect',output,q_ans.ans_1[i])
                    return render(request,'problem.html',{"code": coderead, "accepted": "Incorrect",'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
            else:
                if not(Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user,qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user,qn_no=q_no,code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()
                else:
                    acc = 'Already Solved!!'
            print('correct',output)
            return render(request, 'problem.html', {"code": coderead, "accepted": acc, "q_no":q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 2:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_2)):
                coderead_upd = f'''
words = {q_ans.tc_2[i][0]}
startIndex = {q_ans.tc_2[i][1]}
target = "{q_ans.tc_2[i][2]}"
''' + coderead
                output = execute_code(coderead_upd)[1]

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                print(output)
                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_2[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_2[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect",'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user,qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user,qn_no=q_no,code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html', {"code": coderead, "accepted": acc, "q_no":q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 3:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_3)):
                coderead_upd = f'''
num = {q_ans.tc_3[i]}
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                output = output.strip()

                if output.lower() == q_ans.ans_3[i].lower():
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_3[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect",'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user,qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user,qn_no=q_no,code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html', {"code": coderead, "accepted": acc, "q_no":q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 4:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_4)):
                coderead_upd = f'''
s = "{q_ans.tc_4[i]}"
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                output = output.strip()

                if output == q_ans.ans_4[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_4[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect",'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user,qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user,qn_no=q_no,code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html', {"code": coderead, "accepted": acc, "q_no":q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 5:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_5)):
                coderead_upd = f'''
s = "{q_ans.tc_5[i]}"
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_5[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_5[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect",'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user,qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user,qn_no=q_no,code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html', {"code": coderead, "accepted": acc, "q_no":q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 6:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_6)):
                coderead_upd = f'''
s1 = "{q_ans.tc_6[i][0]}"
s2 = "{q_ans.tc_6[i][1]}"
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_6[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_6[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect", 'q_no': q_no,
                                                            'h_d': eval('q_ans.q' + str(q_no)), 'no_of_q': no_of_q,
                                                            "prev_q": q_no - 1, "next_q": q_no + 1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user, qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user, qn_no=q_no, code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html',
                          {"code": coderead, "accepted": acc, "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 7:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_7)):
                coderead_upd = f'''
code = {q_ans.tc_7[i][0]}
k = {q_ans.tc_7[i][1]}
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = eval(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_7[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_7[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect", 'q_no': q_no,
                                                            'h_d': eval('q_ans.q' + str(q_no)), 'no_of_q': no_of_q,
                                                            "prev_q": q_no - 1, "next_q": q_no + 1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user, qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user, qn_no=q_no, code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html',
                          {"code": coderead, "accepted": acc, "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 8:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_8)):
                coderead_upd = f'''
s = "{q_ans.tc_8[i][0]}"
p = "{q_ans.tc_8[i][1]}"
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = eval(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_8[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_8[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect", 'q_no': q_no,
                                                            'h_d': eval('q_ans.q' + str(q_no)), 'no_of_q': no_of_q,
                                                            "prev_q": q_no - 1, "next_q": q_no + 1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user, qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user, qn_no=q_no, code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html',
                          {"code": coderead, "accepted": acc, "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 9:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_9)):
                coderead_upd = f'''
date1 = "{q_ans.tc_9[i][0]}"
date2 = "{q_ans.tc_9[i][1]}"
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_9[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_9[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect", 'q_no': q_no,
                                                            'h_d': eval('q_ans.q' + str(q_no)), 'no_of_q': no_of_q,
                                                            "prev_q": q_no - 1, "next_q": q_no + 1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user, qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user, qn_no=q_no, code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html',
                          {"code": coderead, "accepted": acc, "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
        return HttpResponse("Method not allowed", status=405)

    if q_no == 10:
        if request.method == "POST":
            Qtn = pbl_m.Questions.objects.get(user=user, qn_no=q_no)
            coderead = request.POST['codearea']

            for i in range(len(q_ans.tc_10)):
                coderead_upd = f'''
arr = {q_ans.tc_10[i][0]}
k = {q_ans.tc_10[i][1]}
''' + coderead
                output = execute_code(coderead_upd)[1]
                print(output)

                if output == 0:
                    return render(request, 'problem.html',
                                  {"code": coderead, "output": output, 'q_no': q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1,
                                   "accepted": "DO NOT USE 'input'"})

                try:
                    output = int(output)
                except:
                    return render(request, 'problem.html',
                                  {"code": coderead, "accepted": "Incorrect return datatype", "q_no": q_no,
                                   'h_d': eval('q_ans.q' + str(q_no)),
                                   'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
                if output == q_ans.ans_10[i]:
                    print(output)
                    pass
                else:
                    print('incorrect', output, q_ans.ans_9[i])
                    return render(request, 'problem.html', {"code": coderead, "accepted": "Incorrect", 'q_no': q_no,
                                                            'h_d': eval('q_ans.q' + str(q_no)), 'no_of_q': no_of_q,
                                                            "prev_q": q_no - 1, "next_q": q_no + 1})
            else:
                if not (Qtn.is_solved):
                    try:
                        usr_code = UserCode.objects.get(user=user, qn_no=q_no)
                        usr_code.code = coderead
                        usr_code.save()
                    except:
                        usr_code = UserCode(user=user, qn_no=q_no, code=coderead)
                        usr_code.save()

                    user.score += score_increment
                    user.questionsAnswered[1] = True
                    user.save()

                    acc = 'Solved!!'
                    Qtn.is_solved = True
                    Qtn.score_given = score_increment
                    Qtn.save()

                else:
                    acc = 'Already Solved!!'
            print('correct', output)
            return render(request, 'problem.html',
                          {"code": coderead, "accepted": acc, "q_no": q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1})
        return HttpResponse("Method not allowed", status=405)



def runcode(request,q_no):

    if not request.user.is_authenticated:
        return redirect('/')
    event = pbl_m.Event.objects.first()
    if not event.start:
        return redirect('/')

    if request.method == "POST":
        codeareadata = request.POST['codearea']
        output = execute_code(codeareadata)[0]

        if output == 0:
            return render(request, 'problem.html',
                          {"code": codeareadata, "output": output, 'q_no': q_no, 'h_d': eval('q_ans.q' + str(q_no)),
                           'no_of_q': no_of_q, "prev_q": q_no - 1, "next_q": q_no + 1, "accepted": "DO NOT USE 'input'"})

        return render(request, 'problem.html', {"code": codeareadata, "output": output, 'q_no':q_no, 'h_d':eval('q_ans.q'+str(q_no)), 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1})
    return HttpResponse("Method not allowed", status=405)


def save_code(request, q_no):

    if not request.user.is_authenticated:
        return redirect('/')
    event = pbl_m.Event.objects.first()
    if not event.start:
        return redirect('/')

    user = Contestant.objects.get(pk=request.user.id)

    if request.method == "POST":
        coderead = request.POST['codearea']
        try:
            code = UserCode.objects.get(user=user, qn_no=q_no)
            code.code = coderead
            code.save()
        except:
            code = UserCode(user=user, qn_no=q_no, code=coderead)
            code.save()

        return render(request,'problem.html', {'code':coderead,'h_d':eval('q_ans.q'+str(q_no)),'q_no':q_no, 'no_of_q':no_of_q, "prev_q":q_no-1,"next_q":q_no+1,'accepted':'Code saved successfully'})
    return HttpResponse("Method not allowed", status=405)


def countdown_timer(event):

    if event:
        time_remaining = event.event_date - timezone.now()  # Calculate time remaining
        hours = time_remaining.seconds // 3600
        minutes = (time_remaining.seconds % 3600) // 60
        seconds = time_remaining.seconds % 60
        data = {
            'name': event.name,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds
        }
    else:
        data = {
            'name': "No Event",
            'hours': 0,
            'minutes': 0,
            'seconds': 0
        }
    return data


def track_question(request):
    if request.user.is_superuser:

        qs = pbl_m.Questions.objects.filter(is_solved=True, checked=False)
        codes = []
        for q in qs:
            code = UserCode.objects.get(user=q.user,qn_no=q.qn_no).code

            codes.append(code)

        qs_ch = pbl_m.Questions.objects.filter(is_solved=True, checked=True)
        codes_ch = []
        for q in qs_ch:
            code = UserCode.objects.get(user=q.user,qn_no=q.qn_no).code

            codes_ch.append(code)

        event = pbl_m.Event.objects.first()
        data = countdown_timer(event)

        context = {'data': data,
                   'qs_ch': qs_ch,
                   'codes_ch': codes_ch,
                   'qs': qs,
                   'codes': codes}

        return render(request, 'db_track.html', context)

    else:
        return HttpResponse('<h1>You are not authenticated to perform this operation</h1>')


def question_checked(request, q_id):
    q = pbl_m.Questions.objects.get(pk=q_id)
    q.checked = True
    q.save()

    return redirect("/problem/admin/")


def reject_ans(request, q_id):
    Qtn = pbl_m.Questions.objects.get(pk=q_id)
    user = Qtn.user

    user.score -= Qtn.score_given
    user.questionsAnswered[1] = True
    user.save()

    Qtn.is_solved = False
    Qtn.score_given = 0
    Qtn.save()

    return redirect("/problem/admin/")
