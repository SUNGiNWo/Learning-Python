# Git Branching Concept

### 1. All Local Branches Check
```bash
git branch
```

### 2. New Branch Create
```bash
git branch <branch-name>
```

### 3. New Branch Create + Direct Switch
```bash
git switch -c <branch-name>
```
**Note:** `-c` ka matlab create hai. `git branch -c` nahi.

### 4. Only Switch Branch
```bash
git switch <branch-name>
```

### 5. Code Apni Branch Par Push Karna
```bash
git push origin <branch-name>
```

### 6. Current Branch Check
```bash
git branch --show-current
```

### 7. Branch Merge Karna

**Important Steps:**
1. Pehle `main` branch par switch karo.
2. Uske baad apni feature branch ko merge karo.
3. Merge successful hone ke baad GitHub par main push karo.
4. Merge se pehle branch ka kaam safe hona chahiye.

```bash
git switch main
git merge <branch-name>
git push origin main
```

### 8. Branch Delete Karna
```bash
git branch -d <branch-name>
```

**Important:** Unmerged branch ko delete mat karo. Pehle uska code merge ya backup karo.

### 9. GitHub Remote Branch Delete
```bash
git push origin --delete <branch-name>
```

### 10. All Branches Commit History
```bash
git log --oneline --graph --all --decorate
```

### 11. Branch-wise Commit History
```bash
git log --oneline <branch-name>
```

### 12. Local Branch GitHub Par First Time Publish
```bash
git push -u origin <branch-name>
```
`-u` upstream tracking set karta hai. Uske baad us branch par simple `git push` aur `git pull` use kar sakte ho.

### 13. Rename Branch Git par branch ko Rename  
```bash 
git branch -m <branch-name> <new-name> 
``` 
`-u` Brnach ko rename aur new name rakhni ki kaam Aata hai.  
### 14. Branch Local to github push 
```bash
git push --set-upstream origin <branch-Name>
```
`-u` github pi new branch push karni ki liya. 
