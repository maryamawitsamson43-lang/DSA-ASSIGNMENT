class Solution(object):
    def compress(self, chars):
        write=0
        read=0
        while read<len(chars):
            letter=chars[read]
            count=0
            while(read<len(chars) and chars[read]==letter):
                count=count+1
                read=read+1
            chars[write]=letter
            write += 1
            if count > 1:
                for c in str(count):
                    chars[write] = c
                    write += 1
        return write
