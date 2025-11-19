let SessionLoad = 1
let s:so_save = &g:so | let s:siso_save = &g:siso | setg so=0 siso=0 | setl so=-1 siso=-1
let v:this_session=expand("<sfile>:p")
silent only
silent tabonly
cd ~/Projects/Calculator
if expand('%') == '' && !&modified && line('$') <= 1 && getline(1) == ''
  let s:wipebuf = bufnr('%')
endif
let s:shortmess_save = &shortmess
if &shortmess =~ 'A'
  set shortmess=aoOA
else
  set shortmess=aoO
endif
badd +39 src/calculator/__init__.py
badd +2 src/calculator/my_widgets/custom_buttons.py
badd +12 term://~/Projects/Calculator//27709:/usr/bin/zsh
badd +17 src/calculator/my_widgets/custom_labels.py
badd +31 src/calculator/core/__init__.py
argglobal
%argdel
$argadd src/calculator/__init__.py
edit src/calculator/__init__.py
let s:save_splitbelow = &splitbelow
let s:save_splitright = &splitright
set splitbelow splitright
wincmd _ | wincmd |
split
1wincmd k
wincmd _ | wincmd |
vsplit
1wincmd h
wincmd w
wincmd w
let &splitbelow = s:save_splitbelow
let &splitright = s:save_splitright
wincmd t
let s:save_winminheight = &winminheight
let s:save_winminwidth = &winminwidth
set winminheight=0
set winheight=1
set winminwidth=0
set winwidth=1
exe '1resize ' . ((&lines * 45 + 30) / 61)
exe 'vert 1resize ' . ((&columns * 104 + 106) / 212)
exe '2resize ' . ((&lines * 45 + 30) / 61)
exe 'vert 2resize ' . ((&columns * 107 + 106) / 212)
exe '3resize ' . ((&lines * 12 + 30) / 61)
argglobal
balt src/calculator/core/__init__.py
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
silent! normal! zE
let &fdl = &fdl
let s:l = 39 - ((23 * winheight(0) + 22) / 45)
if s:l < 1 | let s:l = 1 | endif
keepjumps exe s:l
normal! zt
keepjumps 39
normal! 016|
wincmd w
argglobal
if bufexists(fnamemodify("src/calculator/core/__init__.py", ":p")) | buffer src/calculator/core/__init__.py | else | edit src/calculator/core/__init__.py | endif
if &buftype ==# 'terminal'
  silent file src/calculator/core/__init__.py
endif
balt src/calculator/my_widgets/custom_labels.py
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
silent! normal! zE
let &fdl = &fdl
let s:l = 31 - ((30 * winheight(0) + 22) / 45)
if s:l < 1 | let s:l = 1 | endif
keepjumps exe s:l
normal! zt
keepjumps 31
normal! 012|
wincmd w
argglobal
if bufexists(fnamemodify("term://~/Projects/Calculator//27709:/usr/bin/zsh", ":p")) | buffer term://~/Projects/Calculator//27709:/usr/bin/zsh | else | edit term://~/Projects/Calculator//27709:/usr/bin/zsh | endif
if &buftype ==# 'terminal'
  silent file term://~/Projects/Calculator//27709:/usr/bin/zsh
endif
balt src/calculator/my_widgets/custom_buttons.py
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
let s:l = 1134 - ((11 * winheight(0) + 6) / 12)
if s:l < 1 | let s:l = 1 | endif
keepjumps exe s:l
normal! zt
keepjumps 1134
normal! 0
wincmd w
2wincmd w
exe '1resize ' . ((&lines * 45 + 30) / 61)
exe 'vert 1resize ' . ((&columns * 104 + 106) / 212)
exe '2resize ' . ((&lines * 45 + 30) / 61)
exe 'vert 2resize ' . ((&columns * 107 + 106) / 212)
exe '3resize ' . ((&lines * 12 + 30) / 61)
tabnext 1
if exists('s:wipebuf') && len(win_findbuf(s:wipebuf)) == 0 && getbufvar(s:wipebuf, '&buftype') isnot# 'terminal'
  silent exe 'bwipe ' . s:wipebuf
endif
unlet! s:wipebuf
set winheight=1 winwidth=20
let &shortmess = s:shortmess_save
let &winminheight = s:save_winminheight
let &winminwidth = s:save_winminwidth
let s:sx = expand("<sfile>:p:r")."x.vim"
if filereadable(s:sx)
  exe "source " . fnameescape(s:sx)
endif
let &g:so = s:so_save | let &g:siso = s:siso_save
set hlsearch
nohlsearch
doautoall SessionLoadPost
unlet SessionLoad
" vim: set ft=vim :
