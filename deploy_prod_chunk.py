import sys, time
sys.path.insert(0, '/workspace/platform')
import deploy_prod as dp
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 85
start = time.time()
files = dp.collect()
done = dp.load_manifest()
todo = [f for f in files if f['sha'] not in done]
print('total %d | todo %d' % (len(files), len(todo)))
n = 0
for f in todo:
    if time.time() - start > budget:
        break
    dp.upload(f)
    done.add(f['sha'])
    dp.save_manifest(done)
    n += 1
print('uploaded %d | remaining %d' % (n, len(todo) - n))
